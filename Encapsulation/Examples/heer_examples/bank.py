class BankAccount:

    def __init__(self, name, account_type, balance):
        self.name = name                   # Public
        self._account_type = account_type  # Protected
        self.__balance = balance           # Private

    # Getter
    def get_balance(self):
        return self.__balance

    # Setter
    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Balance cannot be negative")

    # Deposit money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited successfully")
        else:
            print("Enter a valid deposit amount")

    # Withdraw money
    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a valid withdrawal amount")

        elif amount > self.__balance:
            print("Insufficient balance")

        else:
            self.__balance -= amount
            print("Amount withdrawn successfully")

    # Display account details
    def display_details(self):
        print("\nAccount Holder:", self.name)
        print("Account Type:", self._account_type)
        print("Current Balance:", self.__balance)


# Creating an account
account1 = BankAccount("Heer", "Savings", 10000)

# Display details
account1.display_details()

# Deposit
account1.deposit(5000)

# Withdraw
account1.withdraw(2000)

# Get balance
print("\nFinal Balance:", account1.get_balance())

# Try invalid withdrawal
account1.withdraw(20000)