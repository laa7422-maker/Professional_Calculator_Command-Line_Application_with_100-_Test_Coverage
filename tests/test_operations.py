"""
tests/test_operations.py
------------------------
Parameterized unit tests for :mod:`calculator.operations`.

Covers:
- Addition, subtraction, multiplication, division with a wide range of inputs
  including integers, floats, negatives, and zero.
- Division-by-zero raises ``ValueError`` with the expected message.
"""

import pytest

from calculator.operations import add, subtract, multiply, divide


# ---------------------------------------------------------------------------
# Addition
# ---------------------------------------------------------------------------

ADD_CASES = [
    (0, 0, 0),
    (1, 2, 3),
    (-1, -2, -3),
    (-1, 2, 1),
    (1.5, 2.5, 4.0),
    (0.1, 0.2, pytest.approx(0.3)),
    (1_000_000, 2_000_000, 3_000_000),
    (-999, 999, 0),
    (3.14, 2.86, pytest.approx(6.0)),
    (0, -5, -5),
]


@pytest.mark.parametrize("a, b, expected", ADD_CASES)
def test_add(a, b, expected):
    """add(a, b) should return a + b for all numeric inputs."""
    assert add(a, b) == expected


# ---------------------------------------------------------------------------
# Subtraction
# ---------------------------------------------------------------------------

SUBTRACT_CASES = [
    (0, 0, 0),
    (5, 3, 2),
    (3, 5, -2),
    (-1, -1, 0),
    (-5, 3, -8),
    (1.5, 0.5, 1.0),
    (0.3, 0.1, pytest.approx(0.2)),
    (1_000_000, 1, 999_999),
    (0, 100, -100),
    (100, 0, 100),
]


@pytest.mark.parametrize("a, b, expected", SUBTRACT_CASES)
def test_subtract(a, b, expected):
    """subtract(a, b) should return a - b for all numeric inputs."""
    assert subtract(a, b) == expected


# ---------------------------------------------------------------------------
# Multiplication
# ---------------------------------------------------------------------------

MULTIPLY_CASES = [
    (0, 0, 0),
    (0, 5, 0),
    (5, 0, 0),
    (2, 3, 6),
    (-2, 3, -6),
    (-2, -3, 6),
    (1.5, 2.0, 3.0),
    (0.1, 0.1, pytest.approx(0.01)),
    (100, 100, 10_000),
    (-1, 1, -1),
]


@pytest.mark.parametrize("a, b, expected", MULTIPLY_CASES)
def test_multiply(a, b, expected):
    """multiply(a, b) should return a * b for all numeric inputs."""
    assert multiply(a, b) == expected


# ---------------------------------------------------------------------------
# Division – valid inputs
# ---------------------------------------------------------------------------

DIVIDE_CASES = [
    (6, 2, 3.0),
    (5, 2, 2.5),
    (-6, 2, -3.0),
    (-6, -2, 3.0),
    (0, 5, 0.0),
    (1, 3, pytest.approx(1 / 3)),
    (10, 4, 2.5),
    (100, 100, 1.0),
    (7, 1, 7.0),
    (0.5, 0.25, 2.0),
]


@pytest.mark.parametrize("a, b, expected", DIVIDE_CASES)
def test_divide(a, b, expected):
    """divide(a, b) should return a / b for non-zero b."""
    assert divide(a, b) == expected


# ---------------------------------------------------------------------------
# Division – division by zero
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("a", [0, 1, -1, 3.14, 1_000_000])
def test_divide_by_zero(a):
    """divide(a, 0) must raise ValueError with an informative message."""
    with pytest.raises(ValueError, match="Division by zero is not allowed."):
        divide(a, 0)
