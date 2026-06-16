"""
tests/test_engine.py
--------------------
Unit tests for :mod:`calculator.engine`.

Covers:
- calculate dispatches correctly for all four operators.
- calculate propagates ValueError from divide on division-by-zero.
- calculate raises KeyError for an unrecognised operator symbol.
"""

import pytest

from calculator.engine import calculate


# ---------------------------------------------------------------------------
# Dispatch – all four operators
# ---------------------------------------------------------------------------

CALCULATE_CASES = [
    ("+", 3, 4, 7.0),
    ("+", -1, -1, -2.0),
    ("-", 10, 4, 6.0),
    ("-", 0, 5, -5.0),
    ("*", 3, 5, 15.0),
    ("*", -2, 4, -8.0),
    ("/", 10, 2, 5.0),
    ("/", 7, 2, 3.5),
    ("/", 0, 5, 0.0),
    ("+", 0.1, 0.2, pytest.approx(0.3)),
]


@pytest.mark.parametrize("operator, a, b, expected", CALCULATE_CASES)
def test_calculate_valid(operator, a, b, expected):
    """calculate should dispatch to the correct arithmetic function."""
    assert calculate(operator, a, b) == expected


# ---------------------------------------------------------------------------
# Division by zero propagation
# ---------------------------------------------------------------------------

def test_calculate_divide_by_zero():
    """calculate('/') should propagate ValueError from divide."""
    with pytest.raises(ValueError, match="Division by zero is not allowed."):
        calculate("/", 5, 0)


# ---------------------------------------------------------------------------
# Unknown operator
# ---------------------------------------------------------------------------

def test_calculate_unknown_operator():
    """calculate raises KeyError for an unrecognised operator symbol."""
    with pytest.raises(KeyError):
        calculate("%", 5, 3)
