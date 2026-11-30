# Simple example: Sending a notification
class EmailNotifier:
    def __init__(self, sender_email: str):
        self.sender_email = sender_email
        self._smtp_password = "hidden-app-password"  # Encapsulated internal secret

    def send(self, message: str) -> str:
        # Abstraction: caller just calls send() and doesn't see SMTP login/routing
        return f"Sent '{message}' from {self.sender_email}"


notifier = EmailNotifier("alerts@campus.edu")
print(notifier.send("Class starts at 10 AM"))


 