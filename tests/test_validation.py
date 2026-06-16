"""
tests/test_validation.py
------------------------
Unit tests for :mod:`calculator.validation`.

Covers:
- parse_number: valid integers, floats, negative numbers, whitespace handling.
- parse_number: empty string and non-numeric strings raise ValueError.
- parse_operation: all supported keyword and symbol aliases.
- parse_operation: unsupported strings raise ValueError.
"""

import pytest

from calculator.validation import parse_number, parse_operation


# ---------------------------------------------------------------------------
# parse_number – valid inputs
# ---------------------------------------------------------------------------

VALID_NUMBER_CASES = [
    ("0", 0.0),
    ("1", 1.0),
    ("-1", -1.0),
    ("3.14", 3.14),
    ("-3.14", -3.14),
    ("  42  ", 42.0),       # surrounding whitespace
    ("1e3", 1000.0),        # scientific notation
    ("0.0", 0.0),
    ("1000000", 1_000_000.0),
    ("-0.001", -0.001),
]


@pytest.mark.parametrize("raw, expected", VALID_NUMBER_CASES)
def test_parse_number_valid(raw, expected):
    """parse_number should convert valid numeric strings to float."""
    assert parse_number(raw) == pytest.approx(expected)


# ---------------------------------------------------------------------------
# parse_number – invalid inputs
# ---------------------------------------------------------------------------

INVALID_NUMBER_CASES = [
    ("abc", "not a valid number"),
    ("12abc", "not a valid number"),
    ("", "No number was entered"),
    ("   ", "No number was entered"),
    ("--1", "not a valid number"),
    ("1.2.3", "not a valid number"),
    ("inf", 0),   # float('inf') is technically valid; we accept it
]


@pytest.mark.parametrize("raw, match_fragment", [
    ("abc", "not a valid number"),
    ("12abc", "not a valid number"),
    ("", "No number was entered"),
    ("   ", "No number was entered"),
    ("--1", "not a valid number"),
    ("1.2.3", "not a valid number"),
])
def test_parse_number_invalid(raw, match_fragment):
    """parse_number should raise ValueError for non-numeric inputs."""
    with pytest.raises(ValueError, match=match_fragment):
        parse_number(raw)


# ---------------------------------------------------------------------------
# parse_operation – valid inputs
# ---------------------------------------------------------------------------

VALID_OPERATION_CASES = [
    ("add", "+"),
    ("ADD", "+"),
    ("Add", "+"),
    ("+", "+"),
    ("subtract", "-"),
    ("SUBTRACT", "-"),
    ("-", "-"),
    ("multiply", "*"),
    ("MULTIPLY", "*"),
    ("*", "*"),
    ("divide", "/"),
    ("DIVIDE", "/"),
    ("/", "/"),
    ("  add  ", "+"),       # surrounding whitespace
    ("  /  ", "/"),
]


@pytest.mark.parametrize("raw, expected", VALID_OPERATION_CASES)
def test_parse_operation_valid(raw, expected):
    """parse_operation should normalise all supported aliases to a symbol."""
    assert parse_operation(raw) == expected


# ---------------------------------------------------------------------------
# parse_operation – invalid inputs
# ---------------------------------------------------------------------------

INVALID_OPERATION_CASES = [
    "modulo",
    "^",
    "power",
    "",
    "   ",
    "plus",
    "times",
    "x",
    "÷",
]


@pytest.mark.parametrize("raw", INVALID_OPERATION_CASES)
def test_parse_operation_invalid(raw):
    """parse_operation should raise ValueError for unsupported operations."""
    with pytest.raises(ValueError, match="not a recognised operation"):
        parse_operation(raw)
