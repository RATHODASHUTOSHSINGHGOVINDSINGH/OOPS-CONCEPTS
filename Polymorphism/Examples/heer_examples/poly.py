class CreditCard:
    def pay(self):
        print("Payment through Credit Card")


class UPI:
    def pay(self):
        print("Payment through UPI")


class NetBanking:
    def pay(self):
        print("Payment through Net Banking")


payments = [CreditCard(), UPI(), NetBanking()]

for payment in payments:
    payment.pay()