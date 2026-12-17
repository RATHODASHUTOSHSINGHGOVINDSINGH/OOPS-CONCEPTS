 

class CartItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __add__(self, other):
        return self.price + other.price

book = CartItem("Python Book", 500)
pen = CartItem("Notebook", 150)

print("Total cost:", book + pen)  # 650




class Banner:
    def __init__(self, text):
        self.text = text

    def __mul__(self, times):
        # Repeats the banner text `times` number of times
        return Banner((self.text + " ") * times)

    def __str__(self):
        return self.text.strip()

alert = Banner("SALE!")
print(alert * 3)   # SALE! SALE! SALE!