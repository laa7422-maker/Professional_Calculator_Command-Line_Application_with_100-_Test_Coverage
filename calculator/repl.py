"""
calculator/repl.py
------------------
Read-Eval-Print Loop (REPL) for the command-line calculator.

The REPL continuously prompts the user for an operation and two numbers,
computes the result using :mod:`calculator.engine`, and prints the answer.
The session ends when the user types ``quit`` or ``exit``, or sends an
EOF signal (Ctrl-D / Ctrl-Z).
"""

from calculator.engine import calculate
from calculator.validation import parse_number, parse_operation

WELCOME_BANNER = (
    "=" * 50 + "\n"
    "       Python Command-Line Calculator\n"
    "=" * 50 + "\n"
    "Operations : add (+)  subtract (-)  multiply (*)  divide (/)\n"
    "Type 'quit' or 'exit' at any prompt to leave.\n"
    + "=" * 50
)

OPERATOR_SYMBOLS = {
    "+": "+",
    "-": "-",
    "*": "*",
    "/": "/",
}


def _format_result(a: float, operator: str, b: float, result: float) -> str:
    """Return a human-readable result string."""
    # Display integers without a trailing '.0' for cleaner output
    def fmt(n: float) -> str:
        return str(int(n)) if n == int(n) else str(n)

    return f"  Result: {fmt(a)} {operator} {fmt(b)} = {fmt(result)}"


def _prompt(prompt_text: str) -> str:  # pragma: no cover
    """Wrap ``input()`` so it can be patched easily in tests."""
    return input(prompt_text)


def run_repl() -> None:
    """Start the interactive REPL session."""
    print(WELCOME_BANNER)

    while True:
        print()  # blank line between iterations

        # --- Step 1: get operation ---
        try:
            raw_op = _prompt("Enter operation (add, subtract, multiply, divide): ")
        except EOFError:
            print("\nGoodbye!")
            break

        if raw_op.strip().lower() in ("quit", "exit"):
            print("Goodbye!")
            break

        try:
            operator = parse_operation(raw_op)
        except ValueError as exc:
            print(f"  Error: {exc}")
            continue

        # --- Step 2: get first number ---
        try:
            raw_a = _prompt("Enter the first number: ")
        except EOFError:
            print("\nGoodbye!")
            break

        if raw_a.strip().lower() in ("quit", "exit"):
            print("Goodbye!")
            break

        try:
            a = parse_number(raw_a)
        except ValueError as exc:
            print(f"  Error: {exc}")
            continue

        # --- Step 3: get second number ---
        try:
            raw_b = _prompt("Enter the second number: ")
        except EOFError:
            print("\nGoodbye!")
            break

        if raw_b.strip().lower() in ("quit", "exit"):
            print("Goodbye!")
            break

        try:
            b = parse_number(raw_b)
        except ValueError as exc:
            print(f"  Error: {exc}")
            continue

        # --- Step 4: compute and display ---
        try:
            result = calculate(operator, a, b)
            print(_format_result(a, operator, b, result))
        except ValueError as exc:
            print(f"  Error: {exc}")
