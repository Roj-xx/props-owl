from propsowl import config


def can_spend(remaining: int | None, cost: int, floor: int = config.ODDS_BUDGET_FLOOR) -> bool:
    """None means the balance is not known yet, so the call is allowed."""
    return remaining is None or remaining - cost >= floor
