
class Billing:
    def total(self, price, tax=0, discount=0):
        return price + tax - discount

bill = Billing()
print(bill.total(100))             # 100
print(bill.total(100, 18))         # 118
print(bill.total(100, 18, 10))     # 108