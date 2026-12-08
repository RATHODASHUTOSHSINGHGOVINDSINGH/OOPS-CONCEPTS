class Product:
    def __init__(self, price):
        self.__price = price

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value > 0:
            self.__price = value
            print("Price updated")
        else:
            print("Price must be positive")


product = Product(1000)

print(product.price)

product.price = 1500
print(product.price)

product.price = -500