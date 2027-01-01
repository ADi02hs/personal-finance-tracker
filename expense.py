
def add_expense(balance, transactions):

    print("\nSelect Expense Category:")
    print("1. Food")
    print("2. Transport")
    print("3. Shopping")
    print("4. Bills")
    print("5. Other")

    categories = {
        "1": "Food",
        "2": "Transport",
        "3": "Shopping",
        "4": "Bills",
        "5": "Other"
    }

    choice = input("Enter your category (1-5): ")

    if choice not in categories:
        print("Invalid category!")
        return balance

    try:
        expense = float(input("Enter your expense amount: "))

        if expense <= 0:
            print("Expense must be greater than zero!")
            return balance

    except ValueError:
        print("Please enter a valid number!")
        return balance

    category = categories[choice]

    balance = balance - expense

    transactions.append(
        f"Expense: ₹{expense} | Category: {category}"
    )

    print("Expense added:", expense)
    print("Category:", category)
    print("Current balance:", balance)

    return balance
