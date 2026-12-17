from datetime import datetime, timezone

import pytest

from propsowl.model.elo import expected, series_probs, update
from propsowl.sources.types import TeamResult


def result(status="final", home_score=2.0, away_score=1.0):
    when = datetime(2026, 12, 13, tzinfo=timezone.utc)
    return TeamResult("1", "nba", "NBA", when, "H", "A", home_score, away_score, status)


def test_expected():
    assert expected(1500, 1500, 60) == pytest.approx(0.585499, abs=1e-6)


def test_update_home_win():
    r = {"H": 1500.0, "A": 1500.0}
    update(r, result(), 20, 60)
    assert r["H"] == pytest.approx(1508.2900, abs=1e-4)
    assert r["A"] == pytest.approx(1491.7100, abs=1e-4)


def test_update_draw_and_unknown_teams():
    r = {}
    update(r, result(home_score=1.0, away_score=1.0), 20, 0)
    assert r == {"H": 1500, "A": 1500}


@pytest.mark.parametrize("res", [result("postponed", None, None), result("cancelled"), result("final", None, None)])
def test_update_ignores_unplayed(res):
    r = {}
    update(r, res, 20, 60)
    assert r == {}


def test_series_probs():
    bo3 = series_probs(0.6, 3)
    assert bo3["win"] == pytest.approx(0.648)
    assert bo3["2-0"] == pytest.approx(0.36)
    assert bo3["2-1"] == pytest.approx(0.288)
    assert set(bo3) == {"win", "2-0", "2-1", "1-2", "0-2"}
    bo5 = series_probs(0.6, 5)
    assert bo5["win"] == pytest.approx(0.68256)
    for probs in (bo3, bo5):
        assert sum(v for k, v in probs.items() if k != "win") == pytest.approx(1)


def test_series_probs_rejects_even_best_of():
    with pytest.raises(ValueError):
        series_probs(0.6, 2)


def test_map_prob_makes_the_series_win_match_elo():
    from propsowl.model.elo import map_prob

    for p in (0.5, 0.64, 0.8):
        for bo in (1, 3, 5):
            assert abs(series_probs(map_prob(p, bo), bo)["win"] - p) < 1e-9
