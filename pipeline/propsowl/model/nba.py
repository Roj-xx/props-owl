"""NBA prop projection: a weighted sum of what was measured to help on past games.

scripts/fit_model.py fits the weights in model/nba_weights.json through these same functions.
Pace, defence by position, rest, blowout risk and playing-style matchups were tried and did not help.
"""

import json
import re
import unicodedata
from pathlib import Path
from statistics import mean

from propsowl.sources.types import PlayerGame

FITTED = json.loads((Path(__file__).parent / "nba_weights.json").read_text(encoding="utf-8"))
MIN_GAMES = 10  # on past games, players with fewer fell short of the chance we gave them
ROTATION_GAMES, ROTATION_MIN_PLAYED, ROTATION_MINUTES = 10, 3, 12.0


def plain_name(name: str) -> str:
    """One spelling for the box score and a hand-typed list: no accents, punctuation or case."""
    text = "".join(c for c in unicodedata.normalize("NFKD", name) if not unicodedata.combining(c))
    return re.sub(r"[^a-z]", "", text.lower())


def rotation(team_games: list[dict[str, PlayerGame]], stat: str) -> dict[str, tuple[float, float]]:
    """name -> (usual minutes, usual stat) of those who have been playing for this team lately."""
    seen: dict[str, list[PlayerGame]] = {}
    for game in team_games[-ROTATION_GAMES:]:
        for name, g in game.items():
            if g.minutes and stat in g.stats:
                seen.setdefault(name, []).append(g)
    usual = {n: (mean(g.minutes for g in played), mean(g.stats[stat] for g in played)) for n, played in seen.items()
             if len(played) >= ROTATION_MIN_PLAYED}
    return {n: u for n, u in usual.items() if u[0] >= ROTATION_MINUTES}


def inputs(
    stat: str, played: list[PlayerGame], season_mean: float, minutes_factor: float, opp_factor: float, home: bool
) -> list[float] | None:
    """The numbers the weights apply to, or None when there is too little to go on."""
    timed = [(g.stats[stat], g.minutes) for g in played if g.minutes]
    if len(played) < MIN_GAMES or not timed:
        return None
    values = [g.stats[stat] for g in played]
    last10 = values[-10:]
    decay = [0.8 ** i for i in reversed(range(len(last10)))]
    per_minute = sum(v for v, _ in timed[-10:]) / sum(m for _, m in timed[-10:])
    return [
        1.0, mean(last10), season_mean, season_mean * minutes_factor, (opp_factor - 1) * season_mean,
        season_mean if home else -season_mean,
        mean(values[-5:]), sum(v * w for v, w in zip(last10, decay)) / sum(decay),
        per_minute * mean(m for _, m in timed[-5:]), per_minute * timed[-1][1],
    ]


def absence_inputs(
    player: str, season_mean: float, played: list[PlayerGame], usual: dict[str, tuple[float, float]],
    games_by_id: dict[str, dict[str, PlayerGame]], out: set[str],
) -> tuple[float, list[str]]:
    """What the listed teammates free up for this player beyond what his recent games already had.

    Only listed players count, so a list with one name never assumes anything about the others, and a
    listed absence never lowers a projection. A minutes term would have scored a little better but
    could lower it, so it is left out.
    """
    recent = played[-10:]
    share = season_mean / max(sum(stat for _, stat in usual.values()), 1)
    freed, gone = 0.0, []
    for name, (_, mate_stat) in sorted(usual.items(), key=lambda kv: (-kv[1][0], kv[0])):
        if name == player or plain_name(name) not in out:
            continue
        there = sum(bool(name in games_by_id[g.event_id] and games_by_id[g.event_id][name].minutes) for g in recent)
        if there:  # 0: these games were already played without him
            freed += mate_stat * there / len(recent) * share
            gone.append(name)
    return freed, gone


def shift(stat: str, freed: float) -> float:
    """How much of the projection the listed absences account for."""
    return FITTED["weights"][stat]["out"] * freed


def project(stat: str, x: list[float], freed: float = 0.0) -> float:
    usual = sum(w * v for w, v in zip(FITTED["weights"][stat]["base"], x, strict=True))
    return max(usual + shift(stat, freed), 0.0)
