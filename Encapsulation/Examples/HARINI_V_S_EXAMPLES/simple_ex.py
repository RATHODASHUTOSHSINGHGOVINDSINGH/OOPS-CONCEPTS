class Account:
    def __init__(self, balance):
        self.balance = balance

account = Account(5000)
account.balance=-10000

print(account.balance)

