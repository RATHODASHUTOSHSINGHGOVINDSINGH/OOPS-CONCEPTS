from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class UPI(Payment):
    def pay(self,amount):
        print(f"Paid Rs.{amount} using UPI")

class CreditCard(Payment):
    def pay(self,amount):
        print(f"Paid Rs.{amount} using Credit Card")

class NetBanking(Payment):
    def pay(self, amount):
        print(f"Paid Rs.{amount} using Net Banking")

#create objects
pay1 = UPI()
pay2 = CreditCard()
pay3 = NetBanking()

pay1.pay(2000)
pay2.pay(3000)
pay3.pay(4000)