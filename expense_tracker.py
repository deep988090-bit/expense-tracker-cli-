"""
Expense Tracker CLI
A beginner-friendly command-line application for recording and reviewing expenses.
"""

import csv
from datetime import date, datetime
from pathlib import Path

DATA_FILE = Path(__file__).with_name("expenses.csv")
FIELDS = ["id", "date", "category", "description", "amount"]


def load_expenses(file_path=DATA_FILE):
    """Return all saved expenses from a CSV file."""
    if not file_path.exists():
        return []
    with file_path.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_expenses(expenses, file_path=DATA_FILE):
    """Save expenses to a CSV file."""
    with file_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expenses)


def add_expense(category, description, amount, expense_date=None, file_path=DATA_FILE):
    """Add one expense and return the saved record."""
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    if expense_date is None:
        expense_date = date.today().isoformat()
    else:
        # Reject invalid date strings.
        datetime.strptime(expense_date, "%Y-%m-%d")

    expenses = load_expenses(file_path)
    next_id = max((int(item["id"]) for item in expenses), default=0) + 1

    record = {
        "id": str(next_id),
        "date": expense_date,
        "category": category.strip().title(),
        "description": description.strip(),
        "amount": f"{amount:.2f}",
    }
    expenses.append(record)
    save_expenses(expenses, file_path)
    return record


def calculate_total(expenses):
    """Calculate the total amount from a list of expense records."""
    return sum(float(item["amount"]) for item in expenses)


def delete_expense(expense_id, file_path=DATA_FILE):
    """Delete an expense by ID. Return True if it was found."""
    expenses = load_expenses(file_path)
    remaining = [item for item in expenses if item["id"] != str(expense_id)]
    if len(remaining) == len(expenses):
        return False
    save_expenses(remaining, file_path)
    return True


def show_expenses(expenses):
    """Print expenses in a readable table."""
    if not expenses:
        print("\nNo expenses found.")
        return

    print("\nID   DATE        CATEGORY       DESCRIPTION                 AMOUNT")
    print("-" * 76)
    for item in expenses:
        print(
            f'{item["id"]:<4} {item["date"]:<11} '
            f'{item["category"]:<14} {item["description"]:<27} '
            f'₹{float(item["amount"]):>8.2f}'
        )
    print("-" * 76)
    print(f"Total: ₹{calculate_total(expenses):.2f}")


def get_positive_amount(prompt="Enter amount: "):
    """Read and validate a positive numeric amount."""
    while True:
        try:
            amount = float(input(prompt).strip())
            if amount <= 0:
                print("Please enter an amount greater than zero.")
                continue
            return amount
        except ValueError:
            print("Please enter a valid number, such as 125.50.")


def main():
    """Run the interactive menu."""
    while True:
        print("\n====== EXPENSE TRACKER ======")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. View expenses by category")
        print("4. Show total spending")
        print("5. Delete an expense")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            category = input("Category (Food/Travel/Shopping/etc.): ").strip()
            description = input("Description: ").strip()
            if not category or not description:
                print("Category and description cannot be empty.")
                continue
            amount = get_positive_amount()
            try:
                record = add_expense(category, description, amount)
                print(f'Expense added successfully! Your expense ID is {record["id"]}.')
            except (OSError, ValueError) as error:
                print(f"Could not save expense: {error}")

        elif choice == "2":
            show_expenses(load_expenses())

        elif choice == "3":
            category = input("Enter category to search: ").strip().casefold()
            matches = [
                item for item in load_expenses()
                if item["category"].casefold() == category
            ]
            show_expenses(matches)

        elif choice == "4":
            total = calculate_total(load_expenses())
            print(f"\nYour total spending is ₹{total:.2f}")

        elif choice == "5":
            expense_id = input("Enter the expense ID to delete: ").strip()
            if delete_expense(expense_id):
                print("Expense deleted successfully.")
            else:
                print("No expense found with that ID.")

        elif choice == "6":
            print("Thank you for using Expense Tracker. Goodbye!")
            break

        else:
            print("Invalid option. Please choose a number from 1 to 6.")


if __name__ == "__main__":
    main()
