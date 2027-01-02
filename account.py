class Account:

    def __init__(self):
        self.balance = 0.0

    def add_income(self, amount):
        self.balance = self.balance + amount
        print("Income added:", amount)
        print("Current balance:", self.balance)

    def add_expense(self, amount):
        self.balance = self.balance - amount
        print("Expense added:", amount)
        print("Current balance:", self.balance)

    def display_balance(self):
        print("Current balance:", self.balance) 