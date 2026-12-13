import importlib.util
import json
from datetime import datetime, timedelta, timezone
import math
from pathlib import Path

import pytest
from pydantic import TypeAdapter

from propsowl import config
from propsowl.model import props, totals
from propsowl.schema import NormalDist, PoissonDist
from propsowl.sources.types import PlayerGame

CASES = json.loads((Path(__file__).resolve().parents[2] / "data" / "fixtures" / "pover_cases.json").read_text())
NOW = datetime(2026, 12, 13, tzinfo=timezone.utc)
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


CAL_CASES = json.loads((Path(__file__).resolve().parents[2] / "data" / "fixtures" / "calibration_cases.json").read_text())


@pytest.mark.parametrize("case", CAL_CASES)
def test_calibrate_fixture(case):  # the site's tests read the same file
    dist, line, under = DIST.validate_python(case["dist"]), case["line"], case["side"] == "under"
    if under and dist.kind == "poisson":
        line = math.ceil(line) - 1  # a push is not an under
    over = props.calibrate(props.p_over(dist, line), **case["cal"])
    assert (1 - over if under else over) == pytest.approx(case["expected"], abs=1e-6)


def test_calibrate_ends():
    assert props.calibrate(0.0, 0.0, 1.0) == 0.0  # identity changes nothing, not even the ends
    for p in (0.0, 1.0):
        assert 0 < props.calibrate(p, -0.2, 0.6) < 1


def fit_script():
    spec = importlib.util.spec_from_file_location("fit", Path(__file__).parents[1] / "scripts" / "fit_calibration.py")
    script = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(script)
    return script


def test_fit_sees_the_cases_the_site_would_drop(monkeypatch):
    games = [PlayerGame("A", "Home", "Away", f"e{i}", NOW + timedelta(days=i), True, 30, {"points": v})
             for i, v in enumerate([20, 30, 24, 26, 28, 22, 30, 24, 26, 30, 32])]
    monkeypatch.setattr(config, "PROP_CALIBRATION", {"points": (-9.0, 1.0)})  # flips every over
    assert len(list(fit_script().cases(games, "nba", "points"))) == 1


def test_fit_recovers_the_pair():
    raw, hit = [], []
    for i in range(1, 20):  # 1000 cases per raw probability, hit at exactly the calibrated rate
        wins = round(1000 * props.calibrate(i / 20, -0.3, 0.6))
        raw += [i / 20] * 1000
        hit += [1] * wins + [0] * (1000 - wins)
    assert fit_script().fit(raw, hit) == pytest.approx((-0.3, 0.6), abs=0.01)
