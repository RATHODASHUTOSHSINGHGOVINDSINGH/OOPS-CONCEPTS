class CreditCard:
    def pay(self, amount):
        print(f"Paid Rs.{amount} using Credit Card")


class UPI:
    def pay(self, amount):
        print(f"Paid Rs.{amount} using UPI")


class PayPal:
    def pay(self, amount):
        print(f"Paid Rs.{amount} using PayPal")


# Common function
def process_payment(payment_method, amount):
    payment_method.pay(amount)


# Creating objects
card = CreditCard()
upi = UPI()
paypal = PayPal()

# Processing payments
process_payment(card, 2000)
process_payment(upi, 1500)
process_payment(paypal, 3000) 