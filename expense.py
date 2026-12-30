def add_expense(balance, transactions):
    expense = float(input("Enter your expense amount: "))
    balance = balance - expense
    transactions.append(f"Expense: ₹{expense}")
    print("Expense added:", expense)
    print("Current balance:", balance)
    return balance