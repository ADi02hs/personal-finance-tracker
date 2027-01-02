from transaction import Transaction
from account import Account
from storage import save_transactions, load_transactions

print("================================")
print("          FINAGENT")
print("================================")

account = Account()

# Load previously saved transactions
transactions = load_transactions()

# Restore account balance
for transaction in transactions:
    if transaction.transaction_type == "Income":
        account.balance += transaction.amount
    else:
        account.balance -= transaction.amount

print("Previous transactions loaded successfully!")

while True:

    print("\n1. Add Income")
    print("2. Add Expense")
    print("3. View Balance")
    print("4. View Transactions")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1" or choice == "2":

        if choice == "1":
            transaction_type = "Income"
        else:
            transaction_type = "Expense"

        try:
            amount = float(input("Enter amount: "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        category = input("Enter category: ")
        description = input("Enter description: ")
        merchant = input("Enter merchant: ")

        if transaction_type == "Income":
            accepted = account.add_income(amount)
        else:
            accepted = account.add_expense(amount)

        if accepted:

            transaction = Transaction(
                transaction_type,
                amount,
                category,
                description,
                merchant
            )

            transactions.append(transaction)

            save_transactions(transactions)

            print("Transaction added and saved successfully!")

    elif choice == "3":

        account.display_balance()

    elif choice == "4":

        print("\n===== TRANSACTION HISTORY =====")

        for transaction in transactions:
            transaction.display()
            print("-------------------------")

    elif choice == "5":

        print("Thank you for using FinAgent!")
        break

    else:
        print("Invalid choice. Try again.")