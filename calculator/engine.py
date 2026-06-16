"""
calculator/engine.py
--------------------
Calculator engine: maps canonical operator symbols to arithmetic functions
and exposes a single ``calculate`` entry point used by the REPL.
"""

from calculator.operations import add, subtract, multiply, divide

# Maps canonical operator symbol -> callable(a, b) -> float
OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def calculate(operator: str, a: float, b: float) -> float:
    """Dispatch *operator* to the corresponding arithmetic function.

    Parameters
    ----------
    operator:
        A canonical operator symbol: ``'+'``, ``'-'``, ``'*'``, or ``'/'``.
    a:
        The left-hand operand.
    b:
        The right-hand operand.

    Returns
    -------
    float
        The result of the operation.

    Raises
    ------
    KeyError
        If *operator* is not a recognised symbol (should not occur when
        inputs are pre-validated by :mod:`calculator.validation`).
    ValueError
        Propagated from :func:`calculator.operations.divide` on
        division-by-zero.
    """
    operation_fn = OPERATIONS[operator]
    return operation_fn(a, b)
