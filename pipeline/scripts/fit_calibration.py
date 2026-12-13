"""Fit config.PROP_CALIBRATION from past games, walk-forward: each case sees only earlier days.

Rerun at season's end, then copy the "ship" pairs into config.py:
    uv run --project pipeline python pipeline/scripts/fit_calibration.py [state folder]
It reads the model's raw over probability, so an earlier calibration never stacks on the new one.
"""

import sys
from collections import defaultdict
from itertools import groupby
from pathlib import Path
from statistics import mean

import numpy as np
from scipy.optimize import minimize
from scipy.special import expit, logit

from propsowl import config, picks
from propsowl.model.props import P_EPS, p_over
from propsowl.run import SportState
from propsowl.sources.types import Event

GROUPS = {  # name -> (sport, stats that share a pair, fewest cases worth fitting)
    "points/pra": ("nba", ("points", "pra"), 0),
    "rebounds/assists/threes": ("nba", ("rebounds", "assists", "threes"), 0),
    "kills": ("dota2", ("kills",), 500),
}
MIN_PRIOR = 10  # games a player needs before a case counts


def cases(games, sport: str, stat: str):
    """(day, raw over probability, went over) for every prop the model would have made."""
    config.PROP_CALIBRATION = {}  # _prop drops the ones calibration flips; the fit needs them all
    games = sorted((picks._with_pra(g) for g in games), key=lambda g: g.played_at)
    history, allowed = defaultdict(list), defaultdict(lambda: defaultdict(float))
    for day, batch in groupby((g for g in games if stat in g.stats), key=lambda g: g.played_at.date()):
        batch = list(batch)
        conceded = {team: mean(v.values()) for team, v in allowed.items()}
        league = mean(conceded.values()) if conceded else 0
        for g in batch:
            prior = history[g.player, g.team]
            if len(prior) < MIN_PRIOR or g.minutes == 0:  # record.py voids a player who did not play
                continue
            home, away = (g.team, g.opponent) if g.home else (g.opponent, g.team)
            event = Event(id=g.event_id, sport=sport, league="", starts_at=g.played_at, best_of=None,
                          home=home, away=away, status="scheduled")
            prop = picks._prop(event, g.player, g.team, stat, prior, conceded, league)
            if prop:
                yield day, p_over(prop.dist, prop.line), g.stats[stat] > prop.line
        for g in batch:
            history[g.player, g.team].append(g)
            allowed[g.opponent][g.event_id] += g.stats[stat]


def fit(raw, over) -> tuple[float, float]:
    """(a, b) that make sigmoid(a + b*logit(raw)) most likely to have produced `over`."""
    x, y = logit(np.clip(raw, P_EPS, 1 - P_EPS)), np.asarray(over, float)

    def loss(v):
        z = v[0] + v[1] * x
        return np.mean(np.logaddexp(0, z) - y * z), np.array([np.mean(expit(z) - y), np.mean((expit(z) - y) * x)])

    a, b = minimize(loss, (0.0, 1.0), jac=True, method="BFGS").x
    return float(a), float(b)


def bands(rows, a: float, b: float) -> None:
    """Predicted against actual for the side the site would show."""
    raw = np.array([r[1] for r in rows])
    p = raw if (a, b) == (0, 1) else expit(a + b * logit(np.clip(raw, P_EPS, 1 - P_EPS)))
    went_over = np.array([r[2] for r in rows])
    side_over = p >= 0.5
    p_side, hit = np.where(side_over, p, 1 - p), went_over == side_over
    print(f"    all    n={len(rows)} pred={p_side.mean():.3f} hit={hit.mean():.3f} over_share={side_over.mean():.2f}")
    for lo, hi in ((0.5, 0.6), (0.6, 0.7), (0.7, 0.8), (0.8, 0.9), (0.9, 1.01)):
        m = (p_side >= lo) & (p_side < hi)
        if m.any():
            print(f"    {lo:.0%}+   n={m.sum()} pred={p_side[m].mean():.3f} hit={hit[m].mean():.3f}")


def main() -> None:
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else config.ROOT / "data" / "state"
    for name, (sport, stats, floor) in GROUPS.items():
        path = folder / f"{sport}.json"
        games = SportState.model_validate_json(path.read_bytes()).games if path.exists() else []
        rows = [r for stat in stats for r in cases(games, sport, stat)]
        if len(rows) < max(floor, 2):
            print(f"\n{name}: {len(rows)} cases, too few: identity")
            continue
        days = sorted({r[0] for r in rows})
        cut = days[int(len(days) * 0.6)]
        train, held = [r for r in rows if r[0] < cut], [r for r in rows if r[0] >= cut]
        a, b = fit([r[1] for r in train], [r[2] for r in train])
        print(f"\n{name}: {len(rows)} cases {days[0]}..{days[-1]}")
        print(f"  fit before {cut}: a={a:.3f} b={b:.3f}; held out from {cut}, before:")
        bands(held, 0, 1)
        print("  after:")
        bands(held, a, b)
        a, b = fit([r[1] for r in rows], [r[2] for r in rows])
        print(f"  ship (all cases): a={a:.3f} b={b:.3f}")


if __name__ == "__main__":
    main()
