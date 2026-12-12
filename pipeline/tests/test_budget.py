from propsowl.budget import can_spend


def test_budget_floor():
    assert can_spend(102, 2)
    assert not can_spend(101, 2)
    assert can_spend(None, 2)
