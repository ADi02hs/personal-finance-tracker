print("================================")
print("      PERSONAL FINANCE TRACKER")
print("================================")
print()
print("Welcome to your personal finance tracker!")

balance = 0.0
transactions = []

while True:

    print()
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Balance")
    print("4. View Transactions")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        income = float(input("Enter your income amount: "))

        balance = balance + income

        transactions.append(f"Income: ₹{income}")

        print("Income added:", income)
        print("Current balance:", balance)

    elif choice == "2":

        expense = float(input("Enter expense amount: "))

        balance = balance - expense

        transactions.append(f"Expense: ₹{expense}")

        print("Expense added:", expense)
        print("Current balance:", balance)

    elif choice == "3":

        print("Current balance:", balance)

    elif choice == "4":

        print("\n========== TRANSACTION HISTORY ==========")

        for transaction in transactions:
            print(transaction)

        print("=========================================")

    elif choice == "5":

        print("Thank you for using Personal Finance Tracker!")
        break

    else:

        print("Invalid choice. Please try again.")