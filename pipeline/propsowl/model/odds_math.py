from propsowl import config


def implied(odds: float) -> float:
    return 1 / odds


def devig(odds: dict[str, float]) -> dict[str, float]:
    raw = {k: implied(v) for k, v in odds.items()}
    total = sum(raw.values())
    return {k: v / total for k, v in raw.items()}


def blend(model: float, market: float | None, w: float = config.MARKET_WEIGHT) -> float:
    """w is the weight on the market."""
    return model if market is None else w * market + (1 - w) * model
