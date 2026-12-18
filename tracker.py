# Expense Tracker - Installment 6: Every Job a Function
# Author: John Marich J. Castro

line_count = 40


def print_banner():
    """Print the landing page banner."""
    print("=" * line_count)
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * line_count)
    print("\nWelcome! this is your personal expense tracker\n")


def print_menu():
    """Print the main menu options."""
    print("\nMAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


def print_footer(name):
    """Say goodbye and print the footer."""
    print(f"Goodbye, {name}!")
    print("-" * line_count)
    print("Made by: John Marich J. Castro  |  Installment 6")
    print("=" * line_count)


def calculate_tax(subtotal, tax_percent):
    """Return the tax on a subtotal."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return the size message for one expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for one expense and add it to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print(f"  {size_message(amount)}")


def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        number = 1
        for expense in expenses:
            print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']}")
            number += 1


def show_total(expenses, tax_percent, budget):
    """Print the count, totals and budget verdict."""
    subtotal = 0
    count = 0
    for expense in expenses:
        subtotal += expense["amount"]
        count += 1
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    print(f"  {'Expenses:':<14}{count}")
    print(f"  {'Subtotal:':<14}${subtotal}")
    print(f"  {f'Tax ({tax_percent}%):':<14}${tax}")
    print(f"  {'Grand total:':<14}${total}")
    if total > budget:
        print(f"  Over budget by ${total - budget}!")
    elif total > budget * 0.9:
        print(f"  Careful: only ${budget - total} left.")
    else:
        print(f"  Within budget. ${budget - total} left.")


def main():
    """Run the expense tracker."""
    print_banner()
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    expenses = []
    choice = ""
    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ")
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
        else:
            print("  Please choose 1, 2, 3 or 4.")


main()