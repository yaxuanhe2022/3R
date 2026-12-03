"""Unit tests for descriptive statistics."""

import pytest

from my_backend.my_backend import descriptive_stats


def test_descriptive_stats():
    result = descriptive_stats([1, 2, 3])

    assert result["Count"] == 3
    assert result["Mean"] == pytest.approx(2)
    assert result["Median"] == 2
    assert result["Std"] == pytest.approx(1)
    assert result["Min"] == 1
    assert result["Max"] == 3


@pytest.mark.parametrize(
    "numbers, expected",
    [
        ([1, 2, 3], 2),
        ([2, 4, 6], 4),
        ([-3, -2, -1], -2),
        ([0, 0, 3], 1),
    ],
)
def test_mean(numbers, expected):
    result = descriptive_stats(numbers)
    assert result["Mean"] == pytest.approx(expected)


@pytest.mark.parametrize("numbers", [[], [1]])
def test_insufficient_data(numbers):
    with pytest.raises(ValueError, match="At least two"):
        descriptive_stats(numbers)


@pytest.mark.parametrize(
    "numbers",
    [
        [1, float("inf")],
        [1, float("nan")],
    ],
)
def test_non_finite_data(numbers):
    with pytest.raises(ValueError, match="must be finite"):
        descriptive_stats(numbers)


def test_variance():
    """Test sample variance."""
    result = descriptive_stats([1, 2, 3])
    assert result["Variance"] == pytest.approx(1)
