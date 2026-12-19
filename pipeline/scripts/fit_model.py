"""Fit the NBA prop weights, spread and calibration from past seasons, walk-forward: a case sees only earlier days.

Data (CC BY 4.0): player_box_{season}.csv and injury_report_{season}.csv from sportsdataverse-data's
espn_nba_player_boxscores and nba_stats_injury_report releases, in one folder. Download them yourself,
then, at season's end:
    uv run --project pipeline python pipeline/scripts/fit_model.py <folder> [--write]
It prints how the model does on the last season in the folder when fitted on the earlier ones, also for
the few picks the site would have published, then fits on everything. --write saves propsowl/model/nba_weights.json.
"""

import csv
import json
import sys
from collections import defaultdict
from datetime import datetime, timedelta
from itertools import groupby
from pathlib import Path
from statistics import mean
from types import SimpleNamespace

import numpy as np
from scipy.optimize import minimize
from scipy.special import expit, logit

from propsowl import config, picks
from propsowl.model import nba
from propsowl.model.props import P_EPS, calibrate, default_line, make_dist, p_over
from propsowl.sources.nba_stats import STATS as COLUMNS
from propsowl.sources.teams import NBA
from propsowl.sources.types import PlayerGame

STATS = picks.STATS
CALIBRATE = {"points": ("points", "pra"), "counts": ("rebounds", "assists", "threes")}
# the site lets people type any line, so the chance must hold away from ours too: from two steps under to four over
LINE_STEP = {"points": 2, "pra": 3, "rebounds": 1, "assists": 1, "threes": 1}
LINE_STEPS = range(-2, 5)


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
    totals = {}  # of one team's box score, by its id()
    current = None
    for day, batch in groupby(games, key=lambda g: g[1]):
        batch = list(batch)
        if batch[0][0] != current:  # run.py drops last season too
            current = batch[0][0]
            history.clear()
        recent = {t: past[-config.HISTORY_GAMES:] for t, past in history.items()}
        conceded = {s: {} for s in STATS}
        allowed = defaultdict(list)  # defence -> the opposing box scores
        for past in recent.values():
            for game in past:
                allowed[next(iter(game.values())).opponent].append(game)
        for stat in STATS:
            conceded[stat] = {t: mean(totals[id(game)][stat] for game in faced) for t, faced in allowed.items()}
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
                        line = default_line(season_mean)
                        yield {
                            "season": season, "stat": stat, "y": row.stats[stat], "line": line,
                            "id": f"{row.event_id}-{name}-{stat}", "event_id": row.event_id, "starts_at": row.played_at,
                            # what the site would consider: picks._prop
                            "regular": mean(minutes[-5:]) >= config.PROP_MIN_MINUTES and line >= config.PROP_MIN_LINE[stat],
                            "base": nba.inputs(stat, played, season_mean, factor, opp, row.home),
                            "absences": absences,
                        }
        for *_, teams in batch:
            for team, rows in teams.items():
                history[team].append(rows)
                totals[id(rows)] = {s: sum(g.stats.get(s, 0) for g in rows.values()) for s in STATS}


def ridge(x, y):
    penalty = np.eye(x.shape[1])
    penalty[0, 0] = 0
    return np.linalg.solve(x.T @ x + penalty, x.T @ y)


def calibration(raw, over):
    """(a, b) that make sigmoid(a + b*logit(raw)) most likely to have produced `over`."""
    x, y = logit(np.clip(raw, P_EPS, 1 - P_EPS)), np.asarray(over, float)

    def loss(v):
        z = v[0] + v[1] * x
        return np.mean(np.logaddexp(0, z) - y * z), np.array([np.mean(expit(z) - y), np.mean((expit(z) - y) * x)])

    return [float(v) for v in minimize(loss, (0.0, 1.0), jac=True, method="BFGS").x]


def predict(rows, variant, weights):
    mu = np.array([r["base"] for r in rows]) @ weights["base"]
    return np.maximum(mu + np.array([r["absences"] for r in rows]) * weights["out"] if variant == "out" else mu, 0.05)


def swing(mu, y):
    """[a, b, c] of the usual squared miss, a + b*mu + c*mu**2; misses on big numbers count for less."""
    x, w = np.column_stack([np.ones_like(mu), mu, mu**2]), 1 / np.maximum(mu, 0.3) ** 2
    return [float(v) for v in np.linalg.solve((x.T * w) @ x, (x.T * w) @ (y - mu) ** 2)]


def at_lines(stat, rows, mu, spread, steps=(0,)):
    """(raw chance of over, went over) for each row, at our line and that many steps from it."""
    for r, m in zip(rows, mu):
        dist = make_dist(stat, m, spread)
        for line in (r["line"] + k * LINE_STEP[stat] for k in steps):
            if line > 0:
                yield p_over(dist, line), r["y"] > line


def fit(by_stat, variant):
    """(weights per stat, spread per stat, calibration per group) for "base" or "out"."""
    weights, spread, seen = {}, {}, {}
    for stat, rows in by_stat.items():
        x, y = np.array([r["base"] for r in rows]), np.array([r["y"] for r in rows])
        weights[stat] = {"base": ridge(x, y)}
        # absences only explain what is left over, so with nobody listed nothing changes
        freed = np.array([r["absences"] for r in rows])
        weights[stat]["out"] = float(freed @ (y - x @ weights[stat]["base"]) / (freed @ freed + 1))
        mu = predict(rows, variant, weights[stat])
        if stat in CALIBRATE["points"]:
            spread[stat] = swing(mu, y)
        regular = [(r, m) for r, m in zip(rows, mu) if r["regular"]]
        seen[stat] = list(at_lines(stat, *zip(*regular), spread, LINE_STEPS))
    cals = {group: calibration(*zip(*(pair for s in stats for pair in seen[s]))) for group, stats in CALIBRATE.items()}
    return weights, spread, cals


def rated(by_stat, variant, weights, spread, cals):
    """Every "over" the site would consider, with our chance and whether it won."""
    for stat, rows in by_stat.items():
        rows = [r for r in rows if r["regular"]]
        cal = cals[next(g for g, stats in CALIBRATE.items() if stat in stats)]
        for r, (raw, won) in zip(rows, at_lines(stat, rows, predict(rows, variant, weights[stat]), spread)):
            yield SimpleNamespace(id=r["id"], event_id=r["event_id"], starts_at=r["starts_at"], chance=calibrate(raw, *cal), won=won)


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
    for variant, label in (("base", "nobody listed out"), ("out", "absences known")):
        found = list(rated(held, variant, *fit(train, variant)))
        best = picks.choose(found, [], config.BEST_PROPS_A_DAY)
        sure = [c for c in found if c.chance >= config.BEST_MIN_CHANCE]
        loss = -np.mean(np.log([c.chance if c.won else 1 - c.chance for c in found]))
        print(f"  {label:18s} log loss {loss:.5f} on {len(found)}", *(
            f"{name} {len(some)}: said {mean(c.chance for c in some):.3f}, won {mean(c.won for c in some):.3f}"
            for name, some in (("every sure one", sure), ("published", best))), sep=" | ")

    everything = pick(lambda s: True)
    weights, _, _ = fit(everything, "out")
    _, spread, cals = fit(everything, "base")  # most days nothing is listed, so measure for that
    out = {"weights": {s: {} for s in STATS}, "spread": {s: [round(v, 6) for v in c] for s, c in spread.items()}}
    for stat in STATS:
        out["weights"][stat] = {"base": [round(float(w), 6) for w in weights[stat]["base"]], "out": round(weights[stat]["out"], 6)}
    print("calibration to copy into config.py:", {k: [round(v, 3) for v in c] for k, c in cals.items()})
    if "--write" in sys.argv:
        path = Path(nba.__file__).parent / "nba_weights.json"
        path.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
        print("wrote", path)


if __name__ == "__main__":
    main()
