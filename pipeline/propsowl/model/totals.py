from math import exp

from propsowl.model.props import p_over
from propsowl.schema import NormalDist, PoissonDist

NBA_TOTAL_SD = 18.0


def nba_total(home_for: float, home_against: float, away_for: float, away_against: float) -> NormalDist:
    total = (home_for + away_against) / 2 + (away_for + home_against) / 2
    return NormalDist(kind="normal", mean=total, sd=NBA_TOTAL_SD)


def football_lams(
    home_for: float, home_against: float, away_for: float, away_against: float
) -> tuple[float, float]:
    return (home_for + away_against) / 2, (away_for + home_against) / 2


def p_over_goals(lh: float, la: float, line: float) -> float:
    return p_over(PoissonDist(kind="poisson", lam=lh + la), line)


def p_btts(lh: float, la: float) -> float:
    return (1 - exp(-lh)) * (1 - exp(-la))
