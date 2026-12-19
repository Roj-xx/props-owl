import importlib.util
import json
import math
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
from pydantic import TypeAdapter

from propsowl import config
from propsowl.model import nba, props
from propsowl.picks import build_props
from propsowl.schema import NormalDist, PoissonDist
from propsowl.sources.types import Event, PlayerGame

CASES = json.loads((Path(__file__).resolve().parents[2] / "data" / "fixtures" / "pover_cases.json").read_text())
NOW = datetime(2026, 12, 13, tzinfo=timezone.utc)
DIST = TypeAdapter(NormalDist | PoissonDist)


@pytest.mark.parametrize("case", CASES)
def test_p_over_fixture(case):
    got = props.p_over(DIST.validate_python(case["dist"]), case["line"])
    assert got == pytest.approx(case["expected"], abs=1e-6)


def test_make_dist():
    spread = {"points": [4.0, 1.0, 0.0]}
    assert props.make_dist("points", 21.0, spread) == NormalDist(kind="normal", mean=21, sd=5)
    assert props.make_dist("points", 100.0, {"points": [0.0, 0.0, 0.0]}).sd == pytest.approx(math.sqrt(30))  # never too sure
    assert props.make_dist("rebounds", 2.0, spread) == PoissonDist(kind="poisson", lam=2.0)
    assert props.p_over(props.make_dist("points", 0.0, {"points": [0.0, 0.0, 0.0]}), 0.5) == 0.0
    assert {s for s in config.PROP_MIN_LINE if props.make_dist(s, 10.0).kind == "normal"} == {"points", "pra"}


@pytest.mark.parametrize("mean,line", [(26.9, 26.5), (26.4, 25.5), (26.5, 26.5)])
def test_default_line(mean, line):
    assert props.default_line(mean) == line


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


@pytest.fixture(scope="module")
def fit_script():
    spec = importlib.util.spec_from_file_location("fit", Path(__file__).parents[1] / "scripts" / "fit_model.py")
    script = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(script)
    return script


def test_fit_recovers_the_pair(fit_script):
    raw, hit = [], []
    for i in range(1, 20):  # 1000 cases per raw probability, hit at exactly the calibrated rate
        wins = round(1000 * props.calibrate(i / 20, -0.3, 0.6))
        raw += [i / 20] * 1000
        hit += [1] * wins + [0] * (1000 - wins)
    assert fit_script.calibration(raw, hit) == pytest.approx((-0.3, 0.6), abs=0.01)


def test_the_fit_and_the_site_see_the_same_numbers(fit_script):
    """Weights fitted on other inputs than the ones they meet in use would be quietly wrong."""
    rows, games = [], []
    for i in range(13):
        at = NOW + timedelta(days=i - 13)
        box = {team: {name: PlayerGame(name, team, other, f"g{i}", at, team == "Home", 28.0 + i % 5, {
            "points": 12.0 + i, "rebounds": 5.0 + i % 4, "assists": 4.0 + i % 3, "threes": 2.0 + i % 2,
            "pra": 21.0 + i + i % 4 + i % 3}) for name in (f"{team} One", f"{team} Two")}
            for team, other in (("Home", "Away"), ("Away", "Home"))}
        games.append((2027, at.date(), at.replace(tzinfo=None), box))
        rows += [g for squad in box.values() for g in squad.values()]
    tip = NOW + timedelta(hours=3)
    today = {team: {name: PlayerGame(name, team, g.opponent, "now", tip, g.home, 30.0, g.stats) for name, g in squad.items()}
             for team, squad in games[-1][3].items()}
    last_season = (2026, NOW.date() - timedelta(days=200), NOW.replace(tzinfo=None) - timedelta(days=200), {
        team: {name: replace(g, stats={s: 9 * v for s, v in g.stats.items()}) for name, g in squad.items()}
        for team, squad in games[0][3].items()})  # must not count
    seen = {c["id"]: c for c in fit_script.cases([last_season, *games, (2027, tip.date(), tip.replace(tzinfo=None), today)], {})}
    shown = build_props([Event("now", "nba", "NBA", tip, "Home", "Away", None)], rows, NOW)
    assert len(shown) == 4 * 5
    for p in shown:
        case = seen[f"now-{p.player}-{p.stat}"]
        assert case["regular"] and case["line"] == p.line
        assert nba.project(p.stat, case["base"]) == pytest.approx(p.projection)
