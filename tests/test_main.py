from expense_tracker.main import (
    get_valid_amount,
    get_valid_description,
    add_expense,
    main
)
from expense_tracker.ledger import Ledger


def test_get_valid_amount(monkeypatch):
    inputs = iter(["abc", "-5", "100"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    amount = get_valid_amount()

    assert amount == 100.0


def test_get_valid_description(monkeypatch):
    inputs = iter(["", "Lunch"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    description = get_valid_description()

    assert description == "Lunch"


def test_add_expense(monkeypatch):
    inputs = iter([
        "06-12-2026",
        "400",
        "Food",
        "Lunch"
    ])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    ledger = Ledger()
    add_expense(ledger)

    assert len(ledger.expenses) == 1
    assert ledger.expenses[0].amount == 400.0
    assert ledger.expenses[0].category.name == "Food"
    assert ledger.expenses[0].description == "Lunch"


def test_add_expense_empty_category(monkeypatch, capsys):
    inputs = iter(["06-12-2026", "400", ""])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    ledger = Ledger()
    add_expense(ledger)

    captured = capsys.readouterr()

    assert len(ledger.expenses) == 0
    assert "Category cannot be empty!" in captured.out


def test_main_all_menu_options(monkeypatch, capsys):
    inputs = iter([
        "1",
        "06-12-2026",
        "400",
        "Food",
        "Lunch",
        "2",
        "3",
        "4",
        "9",
        "5"
    ])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    captured = capsys.readouterr()

    assert "Expense added successfully." in captured.out
    assert "Lunch" in captured.out
    assert "₹400.00" in captured.out
    assert "Category-wise Report" in captured.out
    assert "INVALID CHOICE!!!" in captured.out
    assert "Have a Good Day" in captured.out