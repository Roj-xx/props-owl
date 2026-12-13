import json
from pathlib import Path

import pytest
from pydantic import TypeAdapter

from propsowl.model import props, totals
from propsowl.schema import NormalDist, PoissonDist

CASES = json.loads((Path(__file__).resolve().parents[2] / "data" / "fixtures" / "pover_cases.json").read_text())
DIST = TypeAdapter(NormalDist | PoissonDist)


@pytest.mark.parametrize("case", CASES)
def test_p_over_fixture(case):
    got = props.p_over(DIST.validate_python(case["dist"]), case["line"])
    assert got == pytest.approx(case["expected"], abs=1e-6)


def test_project():
    assert props.project([27] * 10, 25, 1.0, 1.10, True) == pytest.approx(29.3964)
    assert props.project([27] * 10, 25, 1.0, 1.30, True) == pytest.approx(26.2 * 1.15 * 1.02)
    assert props.project([27] * 10, 25, 1.0, 0.5, False) == pytest.approx(26.2 * 0.85 * 0.98)
    assert props.project([], 25, 1.0, 1.0, True) == pytest.approx(25 * 1.02)
    # minutes scale the season half only: last10 already reflects recent minutes
    assert props.project([27] * 10, 25, 1.2, 1.0, True) == pytest.approx((0.6 * 27 + 0.4 * 25 * 1.2) * 1.02)
    assert props.project([], 25, 1.2, 1.0, False) == pytest.approx(25 * 1.2 * 0.98)


def test_make_dist():
    for stat in ("points", "pra"):
        assert props.make_dist(stat, 20.0, [10, 30]) == NormalDist(kind="normal", mean=20, sd=10)
        assert props.make_dist(stat, 20.0, []).sd == pytest.approx(3.0)
    for stat in ("rebounds", "assists", "threes", "kills", "anytime_goal"):
        assert props.make_dist(stat, 2.0, [1, 3]) == PoissonDist(kind="poisson", lam=2.0)
    with pytest.raises(ValueError):
        props.make_dist("steals", 1.0, [])


def test_zero_projection_stays_a_probability():
    assert props.p_over(props.make_dist("points", 0.0, [0, 0]), 0.5) == 0.0


@pytest.mark.parametrize("mean,line", [(26.9, 26.5), (26.4, 25.5), (26.5, 26.5)])
def test_default_line(mean, line):
    assert props.default_line(mean) == line


def test_totals():
    assert totals.nba_total(110, 100, 120, 108) == NormalDist(kind="normal", mean=219, sd=18)
    assert totals.football_lams(2.0, 1.0, 1.4, 1.6) == pytest.approx((1.8, 1.2))
    # total of two Poissons is Poisson(2.0)
    assert totals.p_over_goals(1.2, 0.8, 2.5) == pytest.approx(0.323324, abs=1e-6)
    assert totals.p_btts(1.5, 1.2) == pytest.approx(0.542881, abs=1e-6)
