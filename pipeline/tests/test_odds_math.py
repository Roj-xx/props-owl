import pytest

from propsowl.model.odds_math import blend, devig, implied


def test_implied():
    assert implied(2.5) == pytest.approx(0.4)


def test_devig():
    d = devig({"A": 1.55, "B": 2.50})
    assert d["A"] == pytest.approx(0.617284, abs=1e-6)
    assert d["B"] == pytest.approx(0.382716, abs=1e-6)
    assert sum(d.values()) == pytest.approx(1)


def test_blend():
    assert blend(0.60, 0.50) == pytest.approx(0.515)  # 15% ours, 85% the odds
    assert blend(0.6, None) == 0.6
