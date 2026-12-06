Expense Tracker
A Python command-line application for recording and managing personal expenses. Supports expense categorization, spending summaries, input validation, and persistent data handling.

Requirements
Python 3.13+
pytest
pytest-cov
Installation
Clone the repository:

git clone https://github.com/harshcode42/expense-tracker.git
cd expense-tracker
Create and activate a virtual environment:

Windows (PowerShell)

python -m venv .venv
.venv\Scripts\Activate.ps1
Install the project and its dependencies:

pip install -r requirements.txt
pip install -e .
pip install pytest pytest-cov
Usage
Start the application:

python -m expense_tracker.main
The application provides an interactive CLI for adding expenses, viewing recorded expenses, calculating total spending, and generating category-wise reports.

Testing
Run the test suite:

python -m pytest -v
Measure test coverage:

python -m pytest --cov=expense_tracker --cov-report=term-missing
The current test suite contains 15 tests with 94% code coverage.

Project Structure
src/
└── expense_tracker/
    ├── __init__.py
    ├── models.py
    ├── ledger.py
    └── main.py

tests/
├── test_expense.py
└── test_main.py

pyproject.toml
requirements.txt
Implementation
The application follows an object-oriented design using Expense, Category, and Ledger classes.

The project uses Python dataclasses, type hints, exception handling, logging, and automated testing with pytest.

Author
Harshwardhan Suryavanshi