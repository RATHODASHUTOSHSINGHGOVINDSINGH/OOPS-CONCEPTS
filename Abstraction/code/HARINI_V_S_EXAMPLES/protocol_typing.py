from typing import Protocol
#typing - python module that provides tools for type hints

class Payment(Protocol):
    def pay(self, amount: float) -> None:
        ... #empty implementation or place-holder

class UPI:
    def pay(self, amount: float) -> None:
        print("UPI Payment:", amount)

class Card:
    def pay(self, amount: float) -> None:
        print("Card payment:", amount)

#payment : Payment - type hint
#here the function expects an object that satisfies the payment protocol
def process_payment(payment : Payment):
    payment.pay(1000)

upi = UPI()
card = Card()
process_payment(upi)
process_payment(card)