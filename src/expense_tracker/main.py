import logging
from .models import Expense, Category
from .ledger import Ledger

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)
# import csv
# import json

# FIELDNAMES = ["id", "date", "amount", "category", "description"]

# expenses = []
# def add_expenses():
#     expense = {
#         "id": len(expenses) + 1,
#         "date": input("Date: ").strip(),
#         "amount": get_valid_amount(),
#         "category": input("Category: ").strip(),
#         "description": get_valid_description(),
#     }

#     expenses.append(expense)
#     print("Expense added successfully")

ledger = Ledger()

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

# def total_expenses():
#     if not expenses:
#         print("No expenses found!")
#         return
#     try:
#         total = sum(float(item["amount"]) for item in expenses)
#         print(f"Total Expenses: ₹{total:.2f}")

#     except(ValueError, KeyError) as error:
#         print("Unable to calculate total!", error)

       
# def list_expenses():
#     if not expenses:
#         print("No data found!")
#         return

#     for expense in expenses:
#         print(
#             f"{expense['id']} | "
#             f"{expense['date']} | "
#             f"{expense['amount']} | "
#             f"{expense['category']} | "
#             f"{expense['description']} | "
#         )

# def save_json(filename= "expenses.json"):
#     try:
#         with open(filename, "w", encoding="utf-8") as file:
#             json.dump(expenses, file, indent=2)

#         print("Expenses saved successfully.")
#     except OSError as error:
#         print("File saving fail!", error)

# def load_json(filename="expenses.json"):
#     global expenses

#     try:
#         with open(filename, "r", encoding="utf-8") as file:
#             expenses = json.load(file)
#         print(f"Expenses loaded from {filename}")

#     except FileNotFoundError:
#         print(f"File not found: {filename}")
#     except json.JSONDecodeError:
#         print("JSON file is invalid or corrupted!")

# def save_csv(filename= "expenses.csv"):
#     try:
#         with open(filename, "w", newline="", encoding="utf-8") as file:
#             writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
#             writer.writeheader()
#             writer.writerows(expenses)

#         print(f"Expenses saved successfully.")

#     except OSError as error:
#         print("File saving fail!", error)

# def load_csv(filename="expenses.csv"):
#     global expenses

#     try:
#         with open(filename, "r", newline="", encoding="utf-8") as file:
#             reader = csv.DictReader(file)
#             expenses = list(reader)
#         print(f"Expenses loaded from {filename}")

#     except FileNotFoundError:
#         print(f"File not found: {filename}")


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

