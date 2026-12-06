from dataclasses import dataclass

@dataclass
class Category:
    name: str

    def display(self) -> None:
        print(f"Category: {self.name}")

@dataclass
class Expense:
    expense_id: int
    date: str
    amount: float
    category: Category
    description: str

    def __post_init__(self) -> None:
        self.amount = float(self.amount)

    def to_dict(self) -> dict:
        return{
            "id": self.expense_id,
            "date": self.date,
            "amount": self.amount,
            "category": self.category.name,
            "description": self.description
        }

    def display(self) -> None:
        print(
            f"{self.expense_id} | "
            f"{self.date} | "
            f"{self.amount} | "
            f"{self.category.name} | "
            f"{self.description} | "
        )