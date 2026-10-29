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
if amount1 > 200:
    print("  Huge expense - are you sure?")
elif amount1 > 100:
    print("  Big expense.")
elif amount1 > 50:
    print("  Moderate expense.")
else:
    print("  Small expense.")

item2 = input("Second expense? ")
amount2 = float(input("Amount? "))
subtotal += amount2
if amount2 > 200:
    print("  Huge expense - are you sure?")
elif amount2 > 100:
    print("  Big expense.")
elif amount2 > 50:
    print("  Moderate expense.")
else:
    print("  Small expense.")

# Warning
if amount1 > 100 and amount2 > 100:
    print("  Two big expenses in a row - slow down!")
 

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

# Confirming
if over_budget:
    print(f"Over budget by ${total - budget}!")
elif total > budget * 0.9:
    print(f"Careful: only ${budget - total} left.")
else:
    print(f"Within budget. ${budget - total} left.")
print("-" * line_count)
print("Made by: John Marich J. Castro  |  Installment 4")