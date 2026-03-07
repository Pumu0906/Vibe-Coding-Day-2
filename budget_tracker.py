# Monthly Budget Tracker

# Ask for total monthly budget
total_budget = float(input("Enter your total monthly budget (LKR): "))

expenses = 0

print("Enter your expenses one by one. Type 'done' to finish.")

while True:
    entry = input("Enter expense: ")

    if entry.lower() == "done":
        break

    expense = float(entry)
    expenses += expense

# Calculate remaining balance
balance = total_budget - expenses

print("Total expenses:", expenses)
print("Remaining balance:", balance)

# Warning message
if balance < 500:
    print("Warning: Low Funds")