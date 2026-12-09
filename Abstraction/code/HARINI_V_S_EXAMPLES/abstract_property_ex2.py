from abc import ABC, abstractmethod

class Product(ABC):
    @property
    @abstractmethod
    def price(self):
        pass

class Laptop(Product):
    @property
    def price(self):
        return 500000

class Mobile(Product):
    @property
    def price(self):
        return 200000

l = Laptop()
m = Mobile()

print("Laptop Price:", l.price)
print("Mobile Price:", m.price)