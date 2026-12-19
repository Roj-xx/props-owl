from math import floor, sqrt

from scipy.special import expit, logit, ndtr, pdtrc

from propsowl.model.nba import FITTED
from propsowl.schema import NormalDist, PoissonDist

P_EPS = 1e-6  # logit(0) is infinite; site/src/lib/pover.ts clips the same way


def make_dist(stat: str, projection: float, spread: dict[str, list[float]] = FITTED["spread"]) -> NormalDist | PoissonDist:
    """Points and pra swing more than a plain count does; how much was measured, as a curve of the projection."""
    if stat not in spread:
        return PoissonDist(kind="poisson", lam=projection)
    a, b, c = spread[stat]
    # 1e-9: never an sd of 0
    variance = max(a + b * projection + c * projection**2, 0.3 * projection, 1e-9)
    return NormalDist(kind="normal", mean=projection, sd=sqrt(variance))


def p_over(dist: NormalDist | PoissonDist, line: float) -> float:
    if dist.kind == "normal":
        return float(ndtr((dist.mean - line) / dist.sd))
    return float(pdtrc(floor(line), dist.lam))


def calibrate(p: float, a: float, b: float) -> float:
    """sigmoid(a + b*logit(p)): pulls an overconfident probability to how often it came true."""
    if (a, b) == (0, 1):
        return p
    return float(expit(a + b * logit(min(max(p, P_EPS), 1 - P_EPS))))


def default_line(season_mean: float) -> float:
    return floor(season_mean - 0.5) + 0.5
