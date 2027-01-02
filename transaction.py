from datetime import date


class Transaction:

    def __init__(self, transaction_type, amount, category, description, merchant):

        self.transaction_type = transaction_type
        self.amount = amount
        self.category = category
        self.description = description
        self.merchant = merchant
        self.date = date.today()

    def display(self):

        print("Transaction Type:", self.transaction_type)
        print("Amount:", self.amount)
        print("Category:", self.category)
        print("Description:", self.description)
        print("Merchant:", self.merchant)
        print("Date:", self.date) 