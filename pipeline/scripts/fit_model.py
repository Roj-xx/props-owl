"""Fit the NBA prop weights and calibration from past seasons, walk-forward: a case sees only earlier days.

Data (CC BY 4.0): player_box_{season}.csv and injury_report_{season}.csv from sportsdataverse-data's
espn_nba_player_boxscores and nba_stats_injury_report releases, in one folder. Download them yourself,
then, at season's end:
    uv run --project pipeline python pipeline/scripts/fit_model.py <folder> [--write]
It prints how the model does on the last season in the folder when fitted on the earlier ones,
then fits on everything. --write saves propsowl/model/nba_weights.json.
"""

import csv
import json
import sys
from collections import defaultdict
from datetime import datetime, timedelta
from itertools import groupby
from pathlib import Path
from statistics import mean, pstdev

import numpy as np
from scipy.optimize import minimize
from scipy.special import expit, logit

from propsowl import config, picks
from propsowl.model import nba
from propsowl.model.props import default_line, make_dist, p_over, project
from propsowl.sources.nba_stats import STATS as COLUMNS
from propsowl.sources.teams import NBA
from propsowl.sources.types import PlayerGame

STATS = ("points", "rebounds", "assists", "threes", "pra")
CALIBRATE = {"points": ("points", "pra"), "counts": ("rebounds", "assists", "threes")}
MIN_RECENT_MINUTES = 18  # scored on these: the site lists a match's most used players


def read_games(folder: Path):
    """[(season, game date, tip, {team: {name: PlayerGame}})] oldest first; tip is naive US Eastern."""
    games = {}
    for path in sorted(folder.glob("player_box_*.csv")):
        for r in csv.DictReader(path.open(encoding="utf-8")):
            if r["season_type"] not in ("2", "3", "5"):
                continue
            tip = datetime.fromisoformat(r["game_date_time"])
            team, other = (NBA.get(r[c], r[c]) for c in ("team_display_name", "opponent_team_display_name"))
            minutes = 0 if r["did_not_play"] == "true" else float(r["minutes"] or 0)
            stats = {ours: float(r[theirs] or 0) for ours, theirs in COLUMNS.items()} if minutes else {}
            game = games.setdefault(r["game_id"], (int(r["season"]), datetime.fromisoformat(r["game_date"]).date(),
                                                   tip.replace(tzinfo=None), defaultdict(dict)))
            row = PlayerGame(r["athlete_display_name"], team, other, r["game_id"], tip, r["home_away"] == "home", minutes, stats)
            game[3][team][row.player] = picks._with_pra(row)
    return sorted((g for g in games.values() if len(g[3]) == 2), key=lambda g: g[2])


def read_reports(folder: Path):
    """(game date, team) -> {report time: plain names listed Out or Doubtful}."""
    reports = defaultdict(dict)
    for path in sorted(folder.glob("injury_report_*.csv")):
        for r in csv.DictReader(path.open(encoding="utf-8")):
            if not r["game_date"]:
                continue
            day = datetime.fromisoformat(r["game_date"]).date()
            names = reports[day, NBA.get(r["team"], r["team"])].setdefault(r["report_datetime"][:19], set())
            if r["current_status"] in ("Out", "Doubtful"):
                last, _, first = r["report_player_name"].partition(",")
                names.add(nba.plain_name(first + last))
    return reports


def cases(games, reports):
    history = defaultdict(list)  # team -> [{name: PlayerGame}] oldest first
    for day, batch in groupby(games, key=lambda g: g[1]):
        batch = list(batch)
        recent = {t: past[-config.HISTORY_GAMES:] for t, past in history.items()}
        conceded = {s: {} for s in STATS}
        allowed = defaultdict(list)  # defence -> the opposing box scores
        for past in recent.values():
            for game in past:
                allowed[next(iter(game.values())).opponent].append(game)
        for stat in STATS:
            conceded[stat] = {t: mean(sum(g.stats.get(stat, 0) for g in game.values()) for game in faced)
                              for t, faced in allowed.items()}
        league = {s: mean(v.values()) if v else 0 for s, v in conceded.items()}
        for season, _, tip, teams in batch:
            for team, rows in teams.items():
                past = recent.get(team, [])
                if len(past) < nba.MIN_GAMES:
                    continue
                by_id = {next(iter(g.values())).event_id: g for g in past}
                versions = reports.get((day, team), {})
                best = max((v for v in versions if v <= (tip - timedelta(hours=1)).isoformat()), default=None)
                usual = {s: nba.rotation(past, s) for s in STATS}
                for name, row in rows.items():
                    played = [g[name] for g in past if name in g and g[name].stats]
                    minutes = [g.minutes for g in played]
                    if not row.minutes or len(played) < nba.MIN_GAMES:
                        continue
                    for stat in STATS:
                        values = [g.stats[stat] for g in played]
                        season_mean = mean(values)
                        if season_mean < 0.5 or row.opponent not in conceded[stat]:
                            continue
                        factor = mean(minutes[-5:]) / mean(minutes)
                        opp = conceded[stat][row.opponent] / league[stat] if league[stat] else 1.0
                        absences = None
                        if best is not None:
                            absences = nba.absence_inputs(name, season_mean, played, usual[stat], by_id, versions[best])[0]
                        yield {
                            "season": season, "stat": stat, "y": row.stats[stat],
                            "shown": mean(m or 0 for m in minutes[-5:]) >= MIN_RECENT_MINUTES,
                            "line": max(default_line(season_mean), 0.5), "spread": pstdev(values[-10:]),
                            "plain": project(values[-10:], season_mean, factor, opp, row.home),
                            "base": nba.inputs(stat, played, season_mean, factor, opp, row.home),
                            "absences": absences,
                        }
        for *_, teams in batch:
            for team, rows in teams.items():
                history[team].append(rows)


def ridge(x, y):
    penalty = np.eye(x.shape[1])
    penalty[0, 0] = 0
    return np.linalg.solve(x.T @ x + penalty, x.T @ y)


def calibration(raw, over):
    x, y = logit(np.clip(raw, 1e-6, 1 - 1e-6)), np.asarray(over, float)

    def loss(v):
        z = v[0] + v[1] * x
        return np.mean(np.logaddexp(0, z) - y * z), np.array([np.mean(expit(z) - y), np.mean((expit(z) - y) * x)])

    return [float(v) for v in minimize(loss, (0.0, 1.0), jac=True, method="BFGS").x]


def chances(stat, rows, mu):
    return np.array([p_over(make_dist(stat, max(m, 0.05), [0.0, 2 * r["spread"]]), r["line"]) for r, m in zip(rows, mu)])


def predict(rows, variant, weights):
    if variant == "plain":
        return np.array([r["plain"] for r in rows])
    mu = np.array([r["base"] for r in rows]) @ weights["base"]
    return mu + np.array([r["absences"] for r in rows]) * weights["out"] if variant == "out" else mu


def fit(by_stat, variant):
    """(weights per stat, calibration per group) for "plain", "base" or "out"."""
    weights, raw = {}, {}
    for stat, rows in by_stat.items():
        y = np.array([r["y"] for r in rows])
        if variant != "plain":
            x = np.array([r["base"] for r in rows])
            weights[stat] = {"base": ridge(x, y)}
            # absences only explain what is left over, so with nobody listed nothing changes
            freed = np.array([r["absences"] for r in rows])
            weights[stat]["out"] = float(freed @ (y - x @ weights[stat]["base"]) / (freed @ freed + 1))
        raw[stat] = chances(stat, rows, predict(rows, variant, weights.get(stat)))
    cals = {group: calibration(np.concatenate([raw[s] for s in stats]),
                               [r["y"] > r["line"] for s in stats for r in by_stat[s]])
            for group, stats in CALIBRATE.items()}
    return weights, cals


def score(by_stat, variant, weights, cals):
    losses, hits = [], []
    for stat, rows in by_stat.items():
        rows = [r for r in rows if r["shown"]]
        a, b = cals[next(g for g, stats in CALIBRATE.items() if stat in stats)]
        p = expit(a + b * logit(np.clip(chances(stat, rows, predict(rows, variant, weights.get(stat))), 1e-6, 1 - 1e-6)))
        over = np.array([r["y"] > r["line"] for r in rows])
        losses.append(-np.log(np.where(over, p, 1 - p)))
        hits.append((p >= 0.5) == over)
    losses = np.concatenate(losses)
    return losses.mean(), np.concatenate(hits).mean(), len(losses)


def main() -> None:
    folder = Path(sys.argv[1])
    every = [c for c in cases(read_games(folder), read_reports(folder)) if c["absences"] is not None]
    last = max(c["season"] for c in every)

    def pick(test):
        out = defaultdict(list)
        for c in every:
            if test(c["season"]):
                out[c["stat"]].append(c)
        return {s: out[s] for s in STATS}

    train, held = pick(lambda s: s < last), pick(lambda s: s == last)
    print(f"held out: season {last} (fitted on earlier seasons only)")
    for variant, label in (("plain", "plain formula"), ("base", "weighted"), ("out", "weighted, absences known")):
        loss, hit, n = score(held, variant, *fit(train, variant))
        print(f"  {label:26s} n={n} log loss {loss:.5f} hit {hit:.3f}")

    everything = pick(lambda s: True)
    out = {"weights": {s: {} for s in STATS}}
    weights, _ = fit(everything, "out")
    _, cals = fit(everything, "base")  # most days nothing is listed, so calibrate for that
    for stat in STATS:
        out["weights"][stat] = {"base": [round(float(w), 6) for w in weights[stat]["base"]], "out": round(weights[stat]["out"], 6)}
    print("calibration to copy into config.py:", {k: [round(v, 3) for v in c] for k, c in cals.items()})
    if "--write" in sys.argv:
        path = Path(nba.__file__).parent / "nba_weights.json"
        path.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
        print("wrote", path)


if __name__ == "__main__":
    main()
