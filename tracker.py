# Expense Tracker - Installment 3: The Tracker Does Math
# Author: John Marich J. Castro

line_count = 40

# Landing page
print("=" * line_count)
print("\t\tEXPENSE TRACKER")
print("\tKnow where your money goes.")
print("=" * line_count)
print("\nWelcome! this is your personal expense tracker\n")

print("MAIN MENU")
print("\t[1] Add an expense\t\t(coming soon)")
print("\t[2] View all expenses\t\t(coming soon)")
print("\t[3] Show total spent\t\t(coming soon)")
print("\t[4] Exit\t\t\t(coming soon)")

# Ask the user's name
name = input("\nWhat's your name? ")
print(f"Welcome, {name}! Let's log two expenses.")

# Ask the two expenses, adding each amount to the subtotal right after reading it
subtotal = 0
item1 = input("First expense? ")
amount1 = float(input("Amount? "))
subtotal += amount1
item2 = input("Second expense? ")
amount2 = float(input("Amount? "))
subtotal += amount2

average = subtotal / 2

# Tax: the user types a whole number (12 means 12%)
tax_percent = float(input("Tax rate %? "))
tax = subtotal * tax_percent / 100
total = subtotal + tax

# Budget
budget = float(input("Your budget? "))
over_budget = total > budget
left = budget - total

# Summary
print(f"\n{'-' * line_count}")
print("SUMMARY")
print(f" - {item1}:\t${amount1}")
print(f" - {item2}:\t${amount2}")
print(f"Subtotal:\t${subtotal}")
print(f"Average:\t${average}")
print(f"Tax ({tax_percent}%):\t${tax}")
print(f"Grand total:\t${total}")
print(f"Over budget?\t{over_budget}")
print(f"Left in budget:\t${left}")
print("-" * line_count)
print("Made by: John Marich J. Castro  |  Installment 3")
