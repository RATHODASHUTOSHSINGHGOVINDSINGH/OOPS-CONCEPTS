class Account:
    def __init__(self):
        self.__balance = 5000
    def display_bal(self):
        print("Balance:", self.__balance)

account = Account()
account.display_bal()
#print(account.__balance)
print(account._Account__balance)