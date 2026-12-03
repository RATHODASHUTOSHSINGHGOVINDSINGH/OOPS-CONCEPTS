class Account:
    def __init__(self):
        self.__balance = 5000
        
    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, amount):
        if amount>= 0:
            self.__balance = amount
        else:
            print("Invalid balance")

#getter
account = Account()
print(account.balance)

#setter
account.balance = 10000
print(account.balance)
account.balance = -500


