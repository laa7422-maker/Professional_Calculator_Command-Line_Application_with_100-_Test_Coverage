# Python Command-Line Calculator

A robust, well-tested command-line calculator built with Python. It features a
Read-Eval-Print Loop (REPL) interface, full arithmetic operations, comprehensive
input validation, graceful error handling, and a continuous integration pipeline
that enforces 100% test coverage on every push.

---

## Table of Contents

1. [Features](#features)
2. [Project Structure](#project-structure)
3. [Prerequisites](#prerequisites)
4. [Installation](#installation)
5. [Usage](#usage)
6. [Running the Tests](#running-the-tests)
7. [Continuous Integration](#continuous-integration)
8. [Design Decisions](#design-decisions)

---

## Features

| Feature | Description |
|---|---|
| **REPL Interface** | Continuously prompts the user for operations and numbers until they choose to quit. |
| **Arithmetic Operations** | Addition (`add` / `+`), Subtraction (`subtract` / `-`), Multiplication (`multiply` / `*`), Division (`divide` / `/`). |
| **Input Validation** | Rejects non-numeric inputs and unrecognised operations with clear error messages. |
| **Error Handling** | Handles division by zero and EOF (Ctrl-D) gracefully without crashing. |
| **100% Test Coverage** | Every code path is exercised by the pytest suite, enforced by the CI pipeline. |
| **GitHub Actions CI** | Automated testing on Python 3.11 and 3.12 for every push and pull request. |

---

## Project Structure

```
calculator/
├── .github/
│   └── workflows/
│       └── ci.yml              # GitHub Actions CI pipeline
├── calculator/
│   ├── __init__.py             # Package initialisation
│   ├── operations.py           # Pure arithmetic functions (add, subtract, multiply, divide)
│   ├── validation.py           # Input parsing and validation helpers
│   ├── engine.py               # Operation dispatcher
│   └── repl.py                 # Interactive REPL session
├── tests/
│   ├── __init__.py
│   ├── test_operations.py      # Parameterized tests for arithmetic functions
│   ├── test_validation.py      # Tests for input parsing and validation
│   ├── test_engine.py          # Tests for the operation dispatcher
│   └── test_repl.py            # Tests for the REPL interface
├── main.py                     # Application entry point
├── pytest.ini                  # pytest and coverage configuration
├── pyproject.toml              # Project metadata and build configuration
├── requirements.txt            # Runtime and test dependencies
├── .gitignore
└── README.md
```

---

## Prerequisites

- Python 3.11 or higher
- `pip` (comes with Python)

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/calculator.git
cd calculator
```

### 2. Create and activate a virtual environment

```bash
# Create
python -m venv .venv

# Activate – macOS / Linux
source .venv/bin/activate

# Activate – Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

Start the calculator REPL:

```bash
python main.py
```

You will see the welcome banner followed by interactive prompts:

```
==================================================
       Python Command-Line Calculator
==================================================
Operations : add (+)  subtract (-)  multiply (*)  divide (/)
Type 'quit' or 'exit' at any prompt to leave.
==================================================

Enter operation (add, subtract, multiply, divide): add
Enter the first number: 12
Enter the second number: 8
  Result: 12 + 8 = 20

Enter operation (add, subtract, multiply, divide): /
Enter the first number: 7
Enter the second number: 2
  Result: 7 / 2 = 3.5

Enter operation (add, subtract, multiply, divide): divide
Enter the first number: 5
Enter the second number: 0
  Error: Division by zero is not allowed.

Enter operation (add, subtract, multiply, divide): quit
Goodbye!
```

### Accepted operation inputs

Both the full word and the operator symbol are accepted, in any case:

| Input | Resolved operation |
|---|---|
| `add`, `ADD`, `+` | Addition |
| `subtract`, `SUBTRACT`, `-` | Subtraction |
| `multiply`, `MULTIPLY`, `*` | Multiplication |
| `divide`, `DIVIDE`, `/` | Division |

### Exiting

Type `quit` or `exit` at any prompt, or press **Ctrl-D** (EOF) to end the session.

---

## Running the Tests

Run the full test suite with coverage reporting:

```bash
python -m pytest -v
```

The `pytest.ini` configuration automatically enables:

- Verbose output (`-v`)
- Coverage measurement for the `calculator` package and `main.py`
- A terminal report showing missing lines (`--cov-report=term-missing`)
- A hard failure if coverage drops below 100% (`--cov-fail-under=100`)

Expected output (abbreviated):

```
tests/test_operations.py::test_add[0-0-0] PASSED
...
tests/test_repl.py::test_repl_successful_calculation[add-3-4-3 + 4 = 7] PASSED
...
----------------------------------------------------------------------
TOTAL                         88      0     12      0   100%
Required test coverage of 100% reached. Total coverage: 100.00%
123 passed in 0.38s
```

---

## Continuous Integration

The project uses **GitHub Actions** (`.github/workflows/ci.yml`) to run the
test suite automatically on every push and pull request.

The pipeline:

1. Checks out the repository.
2. Sets up Python 3.11 and 3.12 in parallel via a matrix strategy.
3. Installs dependencies from `requirements.txt`.
4. Runs `pytest` with `--cov-fail-under=100` — the build **fails** if coverage
   drops below 100%.
5. Uploads the `coverage.xml` report as a build artefact.

---

## Design Decisions

**Separation of concerns.** The project is split into four focused modules:
`operations.py` (pure math), `validation.py` (input parsing), `engine.py`
(dispatch), and `repl.py` (user interaction). This makes each unit independently
testable and keeps the code DRY.

**Consistent exception type.** `divide()` raises `ValueError` (not
`ZeroDivisionError`) so that the REPL's single `except ValueError` block handles
all user-facing errors uniformly.

**Thin `_prompt` wrapper.** `input()` is wrapped in a one-line `_prompt()`
function marked `# pragma: no cover`. This allows tests to patch it cleanly
without needing to patch the built-in, while keeping the untestable I/O boundary
explicit and minimal.

**Parameterized tests.** `@pytest.mark.parametrize` is used throughout to
cover a wide range of numeric inputs (integers, floats, negatives, zero, large
numbers, scientific notation) without duplicating test logic.
