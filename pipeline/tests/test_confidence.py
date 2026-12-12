import pytest

from propsowl.model.confidence import confidence, is_value


@pytest.mark.parametrize(
    "our,implied,sample,want",
    [
        (0.70, 0.62, 10, "high"),
        (0.65, 0.62, 10, "medium"),
        (0.63, 0.62, 10, "low"),
        (0.56, 0.62, 10, "high"),  # disagreement counts in both directions
        (0.9, None, 3, "low"),
        (0.9, 0.5, 4, "low"),
        (0.65, None, 5, "high"),
        (0.35, None, 10, "high"),
        (0.57, None, 10, "medium"),
        (0.55, None, 10, "low"),
    ],
)
def test_confidence(our, implied, sample, want):
    assert confidence(our, implied, sample) == want


def test_is_value():
    assert is_value(0.65, 0.62)
    assert is_value(0.43, 0.40)  # 0.02999999999999997 in floats
    assert not is_value(0.64, 0.62)
    assert not is_value(0.50, 0.62)
    assert not is_value(0.65, None)
