from expense_tracker.models import Category, Expense
from expense_tracker.ledger import Ledger

def test_ledger_starts_empty():
    ledger =Ledger()
    assert ledger.expenses == []

def test_add_expense():
    ledger = Ledger()
    category = Category("Food")

    expense = Expense(
        1,
        "30-11-26",
        500,
        category,
        "Lunch"
    )

    ledger.add_expense(expense)
    assert len(ledger.expenses) == 1

def test_list_expenses(capsys):
    ledger = Ledger()
    category = Category("Food")

    expense = Expense(
        1,
        "30-11-26",
        500,
        category,
        "Lunch"
    )

    ledger.add_expense(expense)
    ledger.list_expenses()

    captured = capsys.readouterr()

    assert "Lunch" in captured.out

def test_total_expenses():
    ledger = Ledger()
    category = Category("Food")

    expense1 = Expense(
        1,
        "30-11-26",
        500,
        category,
        "Lunch"
    )
    expense2 = Expense(
        2,
        "30-11-26",
        350,
        category,
        "Dinner"
    )

    ledger.add_expense(expense1)
    ledger.add_expense(expense2)
    assert ledger.total_expenses() == 850

def test_multiple_total_expenses():
    ledger = Ledger()
    food = Category("Food")
    travel = Category("Travel")


    expense1 = Expense(
        1,
        "30-11-26",
        500,
        food,
        "Lunch"
    )
    expense2 = Expense(
        2,
        "30-11-26",
        350,
        food,
        "Dinner"
    )
    expense3 = Expense(
        3,
        "30-11-26",
        180,
        travel,
        "Bus Fare"
    )

    ledger.add_expense(expense1)
    ledger.add_expense(expense2)
    ledger.add_expense(expense3)
    assert ledger.total_expenses() == 1030

def test_category_name():
    category = Category("Food and Drink")

    assert category.name == "Food and Drink"

def test_expense_amount():
    category = Category("Food")

    expense = Expense(
        1,
        "30-11-26",
        500,
        category,
        "Lunch"
    )

    assert expense.amount == 500
    assert isinstance(expense.amount,(int, float))

def test_category_report(capsys):
    ledger = Ledger()
    food = Category("Food")
    travel = Category("Travel")


    expense1 = Expense(
        1,
        "30-11-26",
        500,
        food,
        "Lunch"
    )
    expense2 = Expense(
        2,
        "30-11-26",
        350,
        food,
        "Dinner"
    )
    expense3 = Expense(
        3,
        "30-11-26",
        180,
        travel,
        "Bus Fare"
    )

    ledger.add_expense(expense1)
    ledger.add_expense(expense2)
    ledger.add_expense(expense3)

    ledger.category_report()

    captured = capsys.readouterr()

    assert "Food" in captured.out
    assert "850.00" in captured.out
    assert "Travel" in captured.out
    assert "180.00" in captured.out

def test_empty_ledger_total():
    ledger = Ledger()

    assert ledger.total_expenses() == 0

def test_empty_category_report(capsys):
    ledger = Ledger()
    ledger.category_report()

    captured = capsys.readouterr()

    assert "No expenses found!" in captured.out
