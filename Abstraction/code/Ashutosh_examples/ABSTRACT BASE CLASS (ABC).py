from abc import ABC, abstractmethod


# Blueprint for any bank account
class BankAccount(ABC):
    def __init__(self, holder_name: str, balance: float):
        self.holder_name = holder_name
        self.balance = balance

    @abstractmethod
    def withdraw(self, amount: float) -> str:
        pass


class SavingsAccount(BankAccount):
    def withdraw(self, amount: float) -> str:
        if amount > self.balance:
            return "Insufficient balance"
        self.balance -= amount
        return f"Withdrew ₹{amount}. Remaining balance: ₹{self.balance}"


acc = SavingsAccount("Riya", 5000)
print(acc.withdraw(7200))