class Notification:
    def __init__(self, recipient, message):
        self.recipient = recipient
        self.message = message

    def send(self):
        print(f"Sending base notification to {self.recipient}")

class EmailNotification(Notification):
    def send_email(self):
        print(f"Email sent to {self.recipient}: '{self.message}'")

# Demonstration
email = EmailNotification("user@example.com", "Your password has been updated.")
email.send()        # Inherited base method
email.send_email()  # Child class specific method