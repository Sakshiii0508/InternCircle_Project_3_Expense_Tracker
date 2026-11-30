
# Project 3: Personal Expense Tracker with CSV
# InternCircle - Python Programming

import csv
import os
from datetime import datetime

FILE = "expenses.csv"

FIELDS = ["date", "category", "description", "amount"]


# Create CSV file if it does not exist
def create_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


# Load all expenses
def load_expenses():
    create_file()

    with open(FILE, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


# Save a new expense
def save_expense(row):
    create_file()

    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(row)


# Validate date
def get_valid_date():
    while True:
        date = input("Enter date (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date
        except ValueError:
            print("Invalid date! Please use YYYY-MM-DD.")


# Validate amount
def get_valid_amount():
    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount < 0:
                print("Amount cannot be negative.")
            elif amount == 0:
                print("Amount must be greater than zero.")
            else:
                return amount

        except ValueError:
            print("Invalid amount! Enter a number.")


# Add expense
def add_expense():
    print("\n===== ADD EXPENSE =====")

    date = get_valid_date()

    category = input("Enter category (Food/Travel/Study/Bills/Fun): ").strip().title()

    if category == "":
        print("Category cannot be empty.")
        return

    description = input("Enter description: ").strip()

    if description == "":
        print("Description cannot be empty.")
        return

    amount = get_valid_amount()

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": f"{amount:.2f}"
    }

    save_expense(expense)

    print("\nExpense added successfully!")


# Display expenses
def display_expenses(expenses):
    if not expenses:
        print("\nNo expenses found.")
        return

    print("\n" + "-" * 65)
    print(f"{'Date':<13}{'Category':<12}{'Description':<22}{'Amount':>10}")
    print("-" * 65)

    for expense in expenses:
        print(
            f"{expense['date']:<13}"
            f"{expense['category']:<12}"
            f"{expense['description']:<22}"
            f"{float(expense['amount']):>10.2f}"
        )

    print("-" * 65)


# View all expenses
def view_expenses():
    print("\n===== ALL EXPENSES =====")
    expenses = load_expenses()
    display_expenses(expenses)


# Filter expenses
def filter_expenses():
    print("\n===== FILTER EXPENSES =====")
    print("1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter your choice: ").strip()

    expenses = load_expenses()

    if choice == "1":
        category = input("Enter category: ").strip().title()

        filtered = [
            e for e in expenses
            if e["category"].lower() == category.lower()
        ]

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ").strip()

        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Invalid month! Use YYYY-MM.")
            return

        filtered = [
            e for e in expenses
            if e["date"][:7] == month
        ]

    else:
        print("Invalid choice!")
        return

    display_expenses(filtered)


# Expense summary
def expense_summary():
    print("\n===== EXPENSE SUMMARY =====")

    expenses = load_expenses()

    if not expenses:
        print("No expenses available.")
        return

    totals = {}

    grand_total = 0
    biggest_expense = max(
        expenses, key=lambda e: float(e["amount"])
    )

    for expense in expenses:
        category = expense["category"]
        amount = float(expense["amount"])

        totals[category] = totals.get(category, 0) + amount
        grand_total += amount

    print("\nCategory-wise Spending:")

    for category, total in totals.items():
        print(f"{category}: Rs. {total:.2f}")

    print(f"\nGrand Total: Rs. {grand_total:.2f}")

    print("\nBiggest Expense:")
    print("Description:", biggest_expense["description"])
    print("Category:", biggest_expense["category"])
    print("Amount: Rs.", biggest_expense["amount"])


# Main menu
def main():
    create_file()

    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            expense_summary()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please select 1 to 5.")


# Start the program
if __name__ == "__main__":
    main()
