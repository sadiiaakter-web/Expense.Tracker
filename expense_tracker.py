"""Personal Expense Tracker
A simple program to record, manage and analyze daily expenses.
"""

CATEGORIES = ["Food", "Transport", "Shopping", "Other"]


expenses = []
monthly_budget = 0.0  




def get_amount(prompt):
    """Keep asking until the user enters a valid positive number."""
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Amount must be greater than zero. Try again.")
            else:
                return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_category():
    """Show the category list and return the chosen category."""
    print("Categories:")
    for i, cat in enumerate(CATEGORIES, start=1):
        print(f"  {i}. {cat}")
    while True:
        try:
            choice = int(input("Choose a category (1-4): "))
            if 1 <= choice <= len(CATEGORIES):
                return CATEGORIES[choice - 1]
            print("Please choose a number between 1 and 4.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def print_expense_table(expense_list):
    """Print a list of expenses in a neat table."""
    print(f"\n{'No.':<5}{'Name':<20}{'Category':<12}{'Amount':>10}")
    print("-" * 47)
    for i, exp in enumerate(expense_list, start=1):
        print(f"{i:<5}{exp['name']:<20}{exp['category']:<12}{exp['amount']:>10.2f}")
    print("-" * 47)


def check_budget():
    """Show a warning if total spending is over the monthly budget."""
    if monthly_budget > 0:
        total = sum(exp["amount"] for exp in expenses)
        if total > monthly_budget:
            over = total - monthly_budget
            print(f"WARNING: You have exceeded your budget of {monthly_budget:.2f} by {over:.2f}!")



def add_expense():
    name = input("Expense name: ").strip()
    if name == "":
        print("Name cannot be empty.")
        return
    amount = get_amount("Amount: ")
    category = get_category()
    expenses.append({"name": name, "amount": amount, "category": category})
    print(f"Added: {name} - {amount:.2f} ({category})")
    check_budget()


def view_expenses():
    if len(expenses) == 0:
        print("No expenses recorded yet.")
        return
    print_expense_table(expenses)


def calculate_total():
    total = sum(exp["amount"] for exp in expenses)
    print(f"Total expenses: {total:.2f}")
    if len(expenses) > 0:
        print(f"Average expense: {total / len(expenses):.2f}")


def category_summary():
    if len(expenses) == 0:
        print("No expenses recorded yet.")
        return
    totals = {cat: 0.0 for cat in CATEGORIES}
    for exp in expenses:
        totals[exp["category"]] += exp["amount"]
    print("\nSpending by category:")
    for cat, amount in totals.items():
        print(f"  {cat:<12}{amount:>10.2f}")


def highest_expense():
    if len(expenses) == 0:
        print("No expenses recorded yet.")
        return
    top = max(expenses, key=lambda e: e["amount"])
    print(f"Highest expense: {top['name']} - {top['amount']:.2f} ({top['category']})")


def top_three():
    if len(expenses) == 0:
        print("No expenses recorded yet.")
        return
    sorted_list = sorted(expenses, key=lambda e: e["amount"], reverse=True)
    print("\nTop 3 highest expenses:")
    print_expense_table(sorted_list[:3])


def filter_by_category():
    if len(expenses) == 0:
        print("No expenses recorded yet.")
        return
    category = get_category()
    filtered = [exp for exp in expenses if exp["category"] == category]
    if len(filtered) == 0:
        print(f"No expenses in {category}.")
    else:
        print_expense_table(filtered)


def set_budget():
    global monthly_budget
    monthly_budget = get_amount("Enter your monthly budget: ")
    print(f"Monthly budget set to {monthly_budget:.2f}")
    check_budget()


def delete_expense():
    if len(expenses) == 0:
        print("No expenses to delete.")
        return
    print_expense_table(expenses)
    try:
        number = int(input("Enter the number of the expense to delete: "))
        if 1 <= number <= len(expenses):
            removed = expenses.pop(number - 1)
            print(f"Deleted: {removed['name']} - {removed['amount']:.2f}")
        else:
            print("That number is not in the list.")
    except ValueError:
        print("Invalid input. Please enter a number.")




def show_menu():
    print("\n===== Personal Expense Tracker =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Calculate Total Expenses")
    print("4. Category Summary")
    print("5. Highest Expense")
    print("6. Delete Expense")
    print("7. Top 3 Highest Expenses")
    print("8. Filter by Category")
    print("9. Set Monthly Budget")
    print("0. Exit")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            calculate_total()
        elif choice == "4":
            category_summary()
        elif choice == "5":
            highest_expense()
        elif choice == "6":
            delete_expense()
        elif choice == "7":
            top_three()
        elif choice == "8":
            filter_by_category()
        elif choice == "9":
            set_budget()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


main()
