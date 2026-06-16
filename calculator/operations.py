"""
calculator/operations.py
------------------------
Pure arithmetic operations for the command-line calculator.

Each function accepts two numeric arguments and returns a numeric result.
Division raises a ValueError on division-by-zero rather than propagating
a ZeroDivisionError so that callers receive a consistent exception type.
"""


def add(a: float, b: float) -> float:
    """Return the sum of *a* and *b*."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference *a* minus *b*."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of *a* and *b*."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return the quotient *a* divided by *b*.

    Raises
    ------
    ValueError
        If *b* is zero.
    """
    if b == 0:
        raise ValueError("Division by zero is not allowed.")
    return a / b
