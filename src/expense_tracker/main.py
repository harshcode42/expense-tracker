import logging
from .models import Expense, Category
from .ledger import Ledger

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

def get_valid_amount() -> float:
    while True:
        try:
            amount = float(input("Enter Amount: "))
            if amount <= 0:
                print("Enter Positive Amount")
                continue
            return amount

        except ValueError as error:
            print("Invalid Amount!", error)

def get_valid_description() -> str:
    while True:
        description = input("Description: ").strip()

        if not description:
            print("Description cannot be empty!")
            continue

        return description

def add_expense(ledger) -> None:
    expense_id = len(ledger.expenses) + 1
    date = input("Date: ").strip()
    amount = get_valid_amount()
    category_name = input("Category: ").strip()
    if not category_name:
        print("Category cannot be empty!")
        return

    description = get_valid_description()
    category = Category(category_name)

    expense = Expense(
        expense_id,
        date,
        amount,
        category,
        description
    )

    ledger.add_expense(expense)
    print("Expense added successfully.")

def main():
    ledger = Ledger()
    while True:
        print("\n=========EXPENSE TRACKER=============")
        print("1. Add Expense")
        print("2. List Expenses")
        print("3. Total Expenses") 
        print("4. Category Report")     
        print("5. Exit")
        choice = input("Select a choice: ").strip()

        if choice =="1":
            add_expense(ledger)   
        elif choice =="2":
            ledger.list_expenses()
        elif choice =="3":
            ledger.total_expenses()
            print(f"Total Expenses: ₹{ledger.total_expenses():.2f}")
        elif choice =="4":
            ledger.category_report()
        elif choice =="5":
            print("Have a Good Day")
            break
        else:
            print("INVALID CHOICE!!!")

if __name__ == "__main__":
    main()

