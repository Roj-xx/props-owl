from math import comb

from propsowl import config
from propsowl.sources.types import TeamResult


def expected(r_a: float, r_b: float, home_adv: float = 0.0) -> float:
    return 1 / (1 + 10 ** (-(r_a + home_adv - r_b) / 400))


def update(ratings: dict[str, float], result: TeamResult, k: float, home_adv: float) -> None:
    home, away = result.home_score, result.away_score
    if result.status != "final" or home is None or away is None:
        return
    r_h = ratings.get(result.home, config.ELO_START)
    r_a = ratings.get(result.away, config.ELO_START)
    score = 1.0 if home > away else 0.0 if home < away else 0.5
    delta = k * (score - expected(r_h, r_a, home_adv))
    ratings[result.home] = r_h + delta
    ratings[result.away] = r_a - delta


def map_prob(p_series: float, best_of: int) -> float:
    """The one-map chance that makes a best_of series win at p_series (Elo here rates whole series)."""
    lo, hi = 0.0, 1.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if series_probs(mid, best_of)["win"] < p_series:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def series_probs(p_map: float, best_of: int) -> dict[str, float]:
    """p_map is the favourite's chance to win one map; scores are favourite-first."""
    if best_of % 2 == 0:
        raise ValueError(f"best_of must be odd, got {best_of}")  # a draw has no "win" split
    need = best_of // 2 + 1
    wins = {
        f"{need}-{lost}": comb(need - 1 + lost, lost) * p_map**need * (1 - p_map) ** lost
        for lost in range(need)
    }
    losses = {
        f"{won}-{need}": comb(need - 1 + won, won) * (1 - p_map) ** need * p_map**won
        for won in reversed(range(need))
    }
    return {"win": sum(wins.values()), **wins, **losses}
