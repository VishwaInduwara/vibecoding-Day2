print("=" * 50)
print("MONTHLY BUDGET TRACKER")
print("=" * 50)

# Get total monthly budget with validation
while True:
    try:
        total_budget = float(input("\nEnter your total monthly budget (LKR): "))
        if total_budget < 0:
            print("Error: Budget cannot be negative. Please enter a valid amount.")
        else:
            break
    except ValueError:
        print("Error: Please enter a valid number.")

expenses = []

# Get expenses from user
print("\nEnter your expenses one by one.")
print("Type 'done' when finished.\n")

while True:
    expense_input = input("Enter expense amount (or 'done' to finish): ")
    
    # Check if user wants to stop
    if expense_input.lower() == "done":
        break
    
    # Validate expense input
    try:
        expense = float(expense_input)
        if expense < 0:
            print("Error: Expense cannot be negative. Please enter a valid amount.")
        else:
            expenses.append(expense)
            print(f"✓ Expense added: LKR {expense:.2f}")
    except ValueError:
        print("Error: Please enter a valid number.")

# Calculate totals
total_expenses = sum(expenses)
remaining_balance = total_budget - total_expenses

# Display summary
print("\n" + "=" * 50)
print("BUDGET SUMMARY")
print("=" * 50)
print(f"Total Budget       : LKR {total_budget:,.2f}")
print(f"Total Expenses     : LKR {total_expenses:,.2f}")
print("-" * 50)
print(f"Remaining Balance  : LKR {remaining_balance:,.2f}")
print("=" * 50)

# Check for low funds warning
if remaining_balance < 500:
    print("\n⚠️  Warning: Low Funds ⚠️")
    print("Your remaining balance is below LKR 500.")

print("\nThank you for using Monthly Budget Tracker!")
