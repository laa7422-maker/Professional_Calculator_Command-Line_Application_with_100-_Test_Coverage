"""
calculator/validation.py
------------------------
Input validation helpers for the command-line calculator.

All public functions raise ``ValueError`` with a human-readable message
when the supplied input does not meet the expected format.
"""

SUPPORTED_OPERATIONS = {
    "add": "+",
    "subtract": "-",
    "multiply": "*",
    "divide": "/",
    "+": "+",
    "-": "-",
    "*": "*",
    "/": "/",
}


def parse_number(raw: str) -> float:
    """Parse *raw* as a floating-point number.

    Parameters
    ----------
    raw:
        The raw string entered by the user.

    Returns
    -------
    float
        The parsed numeric value.

    Raises
    ------
    ValueError
        If *raw* cannot be converted to a float.
    """
    raw = raw.strip()
    if not raw:
        raise ValueError("No number was entered. Please enter a numeric value.")
    try:
        return float(raw)
    except ValueError:
        raise ValueError(
            f"'{raw}' is not a valid number. Please enter an integer or decimal."
        )


def parse_operation(raw: str) -> str:
    """Normalise *raw* to a canonical operator symbol (``+``, ``-``, ``*``, ``/``).

    Parameters
    ----------
    raw:
        The raw string entered by the user (e.g. ``"add"``, ``"+"``, ``"  * "``).

    Returns
    -------
    str
        One of ``'+'``, ``'-'``, ``'*'``, ``'/'``.

    Raises
    ------
    ValueError
        If *raw* does not map to a supported operation.
    """
    normalised = raw.strip().lower()
    if normalised in SUPPORTED_OPERATIONS:
        return SUPPORTED_OPERATIONS[normalised]
    raise ValueError(
        f"'{raw.strip()}' is not a recognised operation. "
        "Supported operations: add (+), subtract (-), multiply (*), divide (/)."
    )
