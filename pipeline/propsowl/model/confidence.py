from propsowl import config
from propsowl.schema import Confidence


def confidence(our: float, implied: float | None, sample: int) -> Confidence:
    if sample < config.MIN_PROP_SAMPLE:
        return "low"
    reference, high, medium = (0.5, 0.15, 0.07) if implied is None else (implied, 0.06, 0.03)
    edge = round(abs(our - reference), 9)  # float noise must not move a threshold
    return "high" if edge >= high else "medium" if edge >= medium else "low"


def is_value(our: float, implied: float | None, margin: float = config.VALUE_MARGIN) -> bool:
    return implied is not None and round(our - implied, 9) >= margin
