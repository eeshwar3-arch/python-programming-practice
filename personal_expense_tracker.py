expenses = []

budget = float(input("Enter your monthly budget: ₹"))

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Spending")
    print("4. Remaining Budget")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Expense name: ")
        category = input("Category: ")
        amount = float(input("Amount: ₹"))

        expense = {
            "name": name,
            "category": category,
            "amount": amount
        }

        expenses.append(expense)

        print("Expense added successfully!")

    elif choice == "2":
        print("\n===== YOUR EXPENSES =====")

        if len(expenses) == 0:
            print("No expenses recorded.")

        for expense in expenses:
            print(
                expense["name"],
                "|", expense["category"],
                "| ₹", expense["amount"]
            )

    elif choice == "3":
        total = sum(expense["amount"] for expense in expenses)
        print("Total spending: ₹", total)

    elif choice == "4":
        total = sum(expense["amount"] for expense in expenses)
        remaining = budget - total

        print("Remaining budget: ₹", remaining)

    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid option. Try again.")
  
