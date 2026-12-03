class Account:
    def __init__(self):
        self.__balance = 5000

    #getter
    def get_balance(self):
        return self.__balance

    #setter
    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Invalid balance amount")

account = Account()

print(account.get_balance())
account.set_balance(10000)

print(account.get_balance())
account.set_balance(-500)