from collections import Counter

from propsowl import config
from propsowl.schema import Sport
from propsowl.sources.types import TeamResult


def expected(r_a: float, r_b: float, home_adv: float = 0.0) -> float:
    return 1 / (1 + 10 ** (-(r_a + home_adv - r_b) / 400))


def rate(results: list[TeamResult], sport: Sport) -> dict[str, float]:
    """Every team's rating after these results. Worked out afresh each run, so a new setting reaches every team."""
    ratings, played = {}, Counter()
    for r in sorted(results, key=lambda r: (r.played_at, r.event_id)):
        if r.status != "final" or r.home_score is None or r.away_score is None:
            continue
        home, away = (ratings.get(t, config.ELO_START) for t in (r.home, r.away))
        score = 1.0 if r.home_score > r.away_score else 0.0 if r.home_score < r.away_score else 0.5
        step = config.ELO_K[sport] * (score - expected(home, away, config.ELO_HOME_ADVANTAGE[sport]))
        for team, rating, change in ((r.home, home, step), (r.away, away, -step)):
            ratings[team] = rating + change * (2 if played[team] < config.ELO_NEW_GAMES else 1)
            played[team] += 1
    return ratings
