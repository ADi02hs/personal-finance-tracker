class Account:

    def __init__(self):
        self.balance = 0.0

    def add_income(self, amount):

        if amount <= 0:
            print("Invalid income amount!")
            return False

        self.balance += amount
        print("Income added:", amount)
        print("Current balance:", self.balance)
        return True

    def add_expense(self, amount):

        if amount <= 0:
            print("Invalid expense amount!")
            return False

        if amount > self.balance:
            print("Insufficient balance!")
            return False

        self.balance -= amount
        print("Expense added:", amount)
        print("Current balance:", self.balance)
        return True

    def display_balance(self):
        print("Current balance:", self.balance)