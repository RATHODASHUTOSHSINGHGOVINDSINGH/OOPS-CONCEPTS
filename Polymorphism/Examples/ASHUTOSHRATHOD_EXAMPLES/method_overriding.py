class Notification:
    def send(self, message):
        print(f"Sending generic notification: {message}")

class EmailNotification(Notification):
    def send(self, message):
        print(f"Sending EMAIL: {message}")

class SMSNotification(Notification):
    def send(self, message):
        print(f"Sending SMS: {message}")

notifications = [EmailNotification(), SMSNotification(), Notification()]

for n in notifications:
    n.send("Your OTP is 482910")