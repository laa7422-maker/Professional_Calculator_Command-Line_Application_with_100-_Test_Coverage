"""
tests/test_repl.py
------------------
Unit tests for :mod:`calculator.repl`.

The REPL is tested by patching ``calculator.repl._prompt`` (our thin wrapper
around ``input()``) with a sequence of pre-canned responses, then capturing
stdout with ``capsys``.

Covers:
- Successful calculation for all four operators.
- Quit / exit at each prompt position.
- EOF (EOFError) at each prompt position.
- Invalid operation string.
- Invalid first number.
- Invalid second number.
- Division by zero error message.
- _format_result helper: integer vs float display.
"""

import pytest
from unittest.mock import patch

from calculator.repl import run_repl, _format_result


# ---------------------------------------------------------------------------
# Helper
# ---------------------------------------------------------------------------

def run_with_inputs(inputs: list[str]) -> str:
    """Run the REPL with *inputs* as successive prompt responses and return stdout."""
    responses = iter(inputs)

    def fake_prompt(_text: str) -> str:
        return next(responses)

    with patch("calculator.repl._prompt", side_effect=fake_prompt):
        run_repl()

    return ""  # capsys is used by callers


# ---------------------------------------------------------------------------
# Successful calculations
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("op, a, b, expected_fragment", [
    ("add", "3", "4", "3 + 4 = 7"),
    ("+", "10", "5", "10 + 5 = 15"),
    ("subtract", "10", "3", "10 - 3 = 7"),
    ("-", "0", "5", "0 - 5 = -5"),
    ("multiply", "6", "7", "6 * 7 = 42"),
    ("*", "-2", "4", "-2 * 4 = -8"),
    ("divide", "10", "2", "10 / 2 = 5"),
    ("/", "7", "2", "7 / 2 = 3.5"),
])
def test_repl_successful_calculation(op, a, b, expected_fragment, capsys):
    """REPL should print the correct result for valid inputs."""
    responses = iter([op, a, b, "quit"])

    def fake_prompt(_text: str) -> str:
        return next(responses)

    with patch("calculator.repl._prompt", side_effect=fake_prompt):
        run_repl()

    captured = capsys.readouterr()
    assert expected_fragment in captured.out


# ---------------------------------------------------------------------------
# Quit / exit at each prompt position
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("quit_word", ["quit", "exit", "QUIT", "EXIT"])
def test_repl_quit_at_operation_prompt(quit_word, capsys):
    """Typing quit/exit at the operation prompt should end the REPL."""
    responses = iter([quit_word])

    def fake_prompt(_text: str) -> str:
        return next(responses)

    with patch("calculator.repl._prompt", side_effect=fake_prompt):
        run_repl()

    captured = capsys.readouterr()
    assert "Goodbye" in captured.out


@pytest.mark.parametrize("quit_word", ["quit", "exit"])
def test_repl_quit_at_first_number_prompt(quit_word, capsys):
    """Typing quit/exit at the first-number prompt should end the REPL."""
    responses = iter(["add", quit_word])

    def fake_prompt(_text: str) -> str:
        return next(responses)

    with patch("calculator.repl._prompt", side_effect=fake_prompt):
        run_repl()

    captured = capsys.readouterr()
    assert "Goodbye" in captured.out


@pytest.mark.parametrize("quit_word", ["quit", "exit"])
def test_repl_quit_at_second_number_prompt(quit_word, capsys):
    """Typing quit/exit at the second-number prompt should end the REPL."""
    responses = iter(["add", "5", quit_word])

    def fake_prompt(_text: str) -> str:
        return next(responses)

    with patch("calculator.repl._prompt", side_effect=fake_prompt):
        run_repl()

    captured = capsys.readouterr()
    assert "Goodbye" in captured.out


# ---------------------------------------------------------------------------
# EOF (EOFError) at each prompt position
# ---------------------------------------------------------------------------

def test_repl_eof_at_operation_prompt(capsys):
    """EOFError at the operation prompt should end the REPL gracefully."""
    def fake_prompt(_text: str) -> str:
        raise EOFError

    with patch("calculator.repl._prompt", side_effect=fake_prompt):
        run_repl()

    captured = capsys.readouterr()
    assert "Goodbye" in captured.out


def test_repl_eof_at_first_number_prompt(capsys):
    """EOFError at the first-number prompt should end the REPL gracefully."""
    responses = iter(["add"])
    call_count = [0]

    def fake_prompt(_text: str) -> str:
        call_count[0] += 1
        if call_count[0] == 1:
            return next(responses)
        raise EOFError

    with patch("calculator.repl._prompt", side_effect=fake_prompt):
        run_repl()

    captured = capsys.readouterr()
    assert "Goodbye" in captured.out


def test_repl_eof_at_second_number_prompt(capsys):
    """EOFError at the second-number prompt should end the REPL gracefully."""
    responses = iter(["add", "5"])
    call_count = [0]

    def fake_prompt(_text: str) -> str:
        call_count[0] += 1
        if call_count[0] <= 2:
            return next(responses)
        raise EOFError

    with patch("calculator.repl._prompt", side_effect=fake_prompt):
        run_repl()

    captured = capsys.readouterr()
    assert "Goodbye" in captured.out


# ---------------------------------------------------------------------------
# Invalid inputs – error messages
# ---------------------------------------------------------------------------

def test_repl_invalid_operation(capsys):
    """An unrecognised operation should print an error and loop."""
    responses = iter(["modulo", "quit"])

    def fake_prompt(_text: str) -> str:
        return next(responses)

    with patch("calculator.repl._prompt", side_effect=fake_prompt):
        run_repl()

    captured = capsys.readouterr()
    assert "Error" in captured.out


def test_repl_invalid_first_number(capsys):
    """A non-numeric first number should print an error and loop."""
    responses = iter(["add", "abc", "quit"])

    def fake_prompt(_text: str) -> str:
        return next(responses)

    with patch("calculator.repl._prompt", side_effect=fake_prompt):
        run_repl()

    captured = capsys.readouterr()
    assert "Error" in captured.out


def test_repl_invalid_second_number(capsys):
    """A non-numeric second number should print an error and loop."""
    responses = iter(["add", "5", "xyz", "quit"])

    def fake_prompt(_text: str) -> str:
        return next(responses)

    with patch("calculator.repl._prompt", side_effect=fake_prompt):
        run_repl()

    captured = capsys.readouterr()
    assert "Error" in captured.out


def test_repl_division_by_zero(capsys):
    """Dividing by zero should print an error message."""
    responses = iter(["divide", "10", "0", "quit"])

    def fake_prompt(_text: str) -> str:
        return next(responses)

    with patch("calculator.repl._prompt", side_effect=fake_prompt):
        run_repl()

    captured = capsys.readouterr()
    assert "Error" in captured.out


# ---------------------------------------------------------------------------
# _format_result helper
# ---------------------------------------------------------------------------

def test_format_result_integers():
    """_format_result should display whole numbers without '.0'."""
    result = _format_result(3.0, "+", 4.0, 7.0)
    assert "3 + 4 = 7" in result
    assert ".0" not in result


def test_format_result_floats():
    """_format_result should display decimal numbers with their decimal part."""
    result = _format_result(7.0, "/", 2.0, 3.5)
    assert "3.5" in result


# ---------------------------------------------------------------------------
# main.py entry point
# ---------------------------------------------------------------------------

def test_main_entry_point(capsys):
    """main() in main.py should invoke run_repl."""
    responses = iter(["quit"])

    def fake_prompt(_text: str) -> str:
        return next(responses)

    with patch("calculator.repl._prompt", side_effect=fake_prompt):
        from main import main
        main()

    captured = capsys.readouterr()
    assert "Goodbye" in captured.out
