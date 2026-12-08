class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

account = BankAccount(10000)

# This will cause AttributeError
print(account._BankAccount__balance)