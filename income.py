def add_income(balance, transactions):
    income =float(input("Enter your income amount: "))

    if income <=0:
        print("Income cannot be negative. Please enter a valid amount.")
        return balance
    balance = balance + income
    transactions.append(f"Income: ₹{income}")
    print("Income added:", income)
    print("Current balance:", balance)
    return balance