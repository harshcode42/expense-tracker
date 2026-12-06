import logging
from .models import Expense

logger = logging.getLogger(__name__)

class Ledger:
    def __init__(self) -> None:
        self.expenses: list[Expense] = []

    def add_expense(self, expense: Expense) -> None:
        self.expenses.append(expense)

        logger.info(
            "Expense added: ID=%s, Amount=%s",
            expense.expense_id,
            expense.amount
        )

    def list_expenses (self) -> None:
        if not self.expenses:
            logger.info("No expenses available to display")
            print("No expenses found!")
            return

        for expense in self.expenses:
            expense.display()

    def total_expenses(self) -> float:
        """Return the total amount of all recorded expenses."""
        return sum(
            expense.amount for expense in self.expenses 
        )

    def category_report(self) -> None:
        if not self.expenses:
            print("No expenses found!")
            return
        report: dict[str,float] = {}

        for expense in self.expenses:
            category = expense.category.name

            report[category] = (
                report.get(category, 0.0) + expense.amount
            )
        print("\nCategory-wise Report")

        for category, amount in report.items():
            print(f"{category}: ₹{amount:.2f}")

