
class Account:
    def __init__(self, account_holder, balance, pin):
        self.account_holder = account_holder  # Public
        self._balance = balance                # Protected (intended for subclass access)
        self.__pin = pin                       # Private (Name-mangled to _Account__pin)

class CheckingAccount(Account):
    def show_balance(self):
        # Protected attributes are accessible in derived classes
        print(f"Account Holder: {self.account_holder}")
        print(f"Available Balance: ${self._balance}")

    def attempt_pin_access(self):
        try:
            # Direct access to private attribute will raise an AttributeError
            print(self.__pin)
        except AttributeError:
            print("Failed! Private attribute '__pin' cannot be directly accessed in subclass.")

# Demonstration
 
acc = CheckingAccount("Raj", 7500.00, 4321)
acc.show_balance()
acc.attempt_pin_access()

    # Accessing private attribute via Name Mangling syntax:
print(f"Accessing via Mangled Name: {acc._Account__pin}")