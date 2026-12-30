def add_income(balance, transactions):
    income =float(input("Enter your income amount: "))
    balance = balance + income
    transactions.append(f"Income: ₹{income}")
    print("Income added:", income)
    print("Current balance:", balance)
    return balance