from math import floor
from statistics import mean, pstdev

from scipy.stats import norm, poisson

from propsowl.schema import NormalDist, PoissonDist

NORMAL_STATS = {"points", "pra"}
POISSON_STATS = {"rebounds", "assists", "threes", "kills", "anytime_goal"}


def project(
    last10: list[float], season_mean: float, minutes_factor: float, opp_factor: float, home: bool
) -> float:
    season = season_mean * minutes_factor  # not last10: recent minutes are already in it
    base = 0.6 * mean(last10) + 0.4 * season if last10 else season
    return base * min(max(opp_factor, 0.85), 1.15) * (1.02 if home else 0.98)


def make_dist(stat: str, projection: float, last10: list[float]) -> NormalDist | PoissonDist:
    if stat in POISSON_STATS:
        return PoissonDist(kind="poisson", lam=projection)
    if stat not in NORMAL_STATS:
        raise ValueError(f"unknown stat: {stat}")
    spread = pstdev(last10) if last10 else 0.0
    # 1e-9: an all-zero history would give sd 0, which makes scipy return nan
    return NormalDist(kind="normal", mean=projection, sd=max(spread, 0.15 * projection, 1e-9))


def p_over(dist: NormalDist | PoissonDist, line: float) -> float:
    if dist.kind == "normal":
        return float(norm.sf(line, dist.mean, dist.sd))
    return float(poisson.sf(floor(line), dist.lam))


def default_line(season_mean: float) -> float:
    """Not for anytime_goal, whose line is always 0.5."""
    return floor(season_mean - 0.5) + 0.5
