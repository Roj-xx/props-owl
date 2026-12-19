from datetime import datetime, timedelta, timezone

import pytest

from propsowl import config
from propsowl.model.elo import expected, rate
from propsowl.sources.types import TeamResult


def result(n=0, home_score=2.0, away_score=1.0, status="final", home="H", away="A"):
    when = datetime(2026, 12, 1, tzinfo=timezone.utc) + timedelta(days=n)
    return TeamResult(f"e{n}", "mlbb", "L", when, home, away, home_score, away_score, status)


def test_expected():
    assert expected(1500, 1500, 60) == pytest.approx(0.585499, abs=1e-6)


def test_a_win_moves_both_teams_and_twice_as_far_while_they_are_new():
    k = config.ELO_K["mlbb"]
    assert rate([result()], "mlbb") == {"H": 1500 + k, "A": 1500 - k}  # half of K, doubled
    level = [result(n, 1, 1) for n in range(config.ELO_NEW_GAMES)]  # draws between equals change nothing
    assert rate([*level, result(99)], "mlbb") == {"H": 1500 + k / 2, "A": 1500 - k / 2}


def test_home_advantage_is_expected_not_rewarded():
    ratings = rate([result()], "nba")
    assert ratings["H"] - 1500 == pytest.approx(2 * 30 * (1 - expected(1500, 1500, 45)))


def test_the_order_results_arrive_in_does_not_matter():
    results = [result(n, n % 3, 1, away=f"T{n % 4}") for n in range(12)]
    assert rate(results[::-1], "mlbb") == rate(results, "mlbb")


@pytest.mark.parametrize("res", [
    result(home_score=None, away_score=None, status="postponed"), result(status="cancelled"),
    result(home_score=None, away_score=None),
])
def test_unplayed_games_do_not_count(res):
    assert rate([res], "mlbb") == {}
