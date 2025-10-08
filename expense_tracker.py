# main Python file
from database import (
    add_expense,
    view_expenses,
    update_expense,
    delete_expense,
    get_summary_by_category,
    get_summary_by_month,
    filter_expenses
)
from datetime import datetime

def validate_date(date_str):
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def main_menu():
    while True:
        print("\n========== PERSONAL EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Update Expense")
        print("4. Delete Expense")
        print("5. Summary by Category")
        print("6. Summary by Month")
        print("7. Filter Expenses (by Date/Category)")
        print("8. Exit")

        choice = input("\nEnter choice (1–8): ")

        if choice == "1":
            add_expense_cli()
        elif choice == "2":
            show_expenses()
        elif choice == "3":
            update_expense_cli()
        elif choice == "4":
            delete_expense_cli()
        elif choice == "5":
            show_summary_by_category()
        elif choice == "6":
            show_summary_by_month()
        elif choice == "7":
            filter_expenses_cli()
        elif choice == "8":
            print("Goodbye! 👋")
            break
        else:
            print("❌ Invalid choice! Try again.")

def add_expense_cli():
    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be greater than 0.")
            return
        date = input("Enter date (YYYY-MM-DD): ")
        if not validate_date(date):
            print("Invalid date format!")
            return
        note = input("Enter note: ")
        category = input("Enter category (e.g., Food, Travel, Bills): ") or "General"
        add_expense(amount, date, note, category)
        print("✅ Expense added successfully!")
    except ValueError:
        print("Invalid amount! Please enter a number.")

def show_expenses(expenses=None):
    if expenses is None:
        expenses = view_expenses()
    if not expenses:
        print("No expenses found.")
        return
    print("\nID | Amount | Date | Note | Category")
    print("------------------------------------------")
    for exp in expenses:
        print(f"{exp[0]} | ₹{exp[1]:.2f} | {exp[2]} | {exp[3]} | {exp[4]}")

def update_expense_cli():
    show_expenses()
    try:
        expense_id = int(input("\nEnter Expense ID to update: "))
        amount = float(input("New amount: "))
        date = input("New date (YYYY-MM-DD): ")
        if not validate_date(date):
            print("Invalid date format!")
            return
        note = input("New note: ")
        category = input("New category: ") or "General"
        update_expense(expense_id, amount, date, note, category)
        print("✅ Expense updated successfully!")
    except ValueError:
        print("Invalid input! Try again.")

def delete_expense_cli():
    show_expenses()
    try:
        expense_id = int(input("\nEnter Expense ID to delete: "))
        delete_expense(expense_id)
        print("🗑 Expense deleted successfully!")
    except ValueError:
        print("Invalid ID! Must be a number.")

def show_summary_by_category():
    summary = get_summary_by_category()
    if not summary:
        print("No data to summarize.")
        return
    print("\nCategory-wise Spending Summary:")
    print("--------------------------------")
    total = 0
    for cat, amt in summary:
        print(f"{cat}: ₹{amt:.2f}")
        total += amt
    print("--------------------------------")
    print(f"Total Spent: ₹{total:.2f}")

def show_summary_by_month():
    summary = get_summary_by_month()
    if not summary:
        print("No monthly data available.")
        return
    print("\nMonth-wise Spending Summary:")
    print("--------------------------------")
    for month, amt in summary:
        print(f"{month}: ₹{amt:.2f}")

def filter_expenses_cli():
    print("\nFilter Options:")
    date = input("Enter date (YYYY-MM-DD) or press Enter to skip: ")
    if date and not validate_date(date):
        print("Invalid date format!")
        return
    category = input("Enter category (optional): ")
    results = filter_expenses(date=date if date else None, category=category if category else None)
    if not results:
        print("No matching expenses found.")
    else:
        print("\nFiltered Results:")
        show_expenses(results)

if __name__ == "__main__":
    main_menu()
