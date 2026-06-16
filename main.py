"""
main.py
-------
Entry point for the command-line calculator application.

Usage
-----
    python main.py
"""

from calculator.repl import run_repl


def main() -> None:
    """Launch the calculator REPL."""
    run_repl()


if __name__ == "__main__":  # pragma: no cover
    main()
