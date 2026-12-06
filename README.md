# Expense Tracker

A Python-based command-line application for managing personal expenses. It provides expense recording, category-wise tracking, spending summaries, and input validation.

## Requirements

- Python 3.13+
- pytest
- pytest-cov

## Installation

Clone the repository:

```bash
git clone https://github.com/harshcode42/expense-tracker.git
cd expense-tracker
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies and the package:

```bash
python -m pip install -r requirements.txt
python -m pip install -e .
```

## Usage

Run the application:

```bash
python -m expense_tracker.main
```

The application provides an interactive menu for adding expenses, listing transactions, calculating total expenses, and generating category-wise reports.

## Testing

Run the test suite:

```bash
python -m pytest -v
```

Run tests with coverage:

```bash
python -m pytest --cov=expense_tracker --cov-report=term-missing
```

Current test results:

- Tests: 15 passed
- Code coverage: 94%

## Implementation

The application uses an object-oriented design built around three core classes:

- `Expense` - Represents an individual expense.
- `Category` - Represents an expense category.
- `Ledger` - Manages expenses and generates reports.

Additional implementation details include:

- Python dataclasses
- Type hints
- Exception handling
- Logging
- pytest-based automated testing
- src/ package layout

## Project Structure

```text
expense-tracker/
├── src/
│   └── expense_tracker/
│       ├── __init__.py
│       ├── models.py
│       ├── ledger.py
│       └── main.py
├── tests/
│   ├── test_expense.py
│   └── test_main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Author

Harshwardhan Suryavanshi

## Repository

https://github.com/harshcode42/expense-tracker