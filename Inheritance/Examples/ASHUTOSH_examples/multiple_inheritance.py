class Writer:
    def write_text(self):
        print("Writing content text...")

class Publisher:
    def publish(self):
        print("Publishing content to platform...")

class Author(Writer, Publisher):
    def sign_copies(self):
        print("Signing books for readers...")

# Demonstration
 
author = Author()
author.write_text()   # Inherited from Writer
author.publish()      # Inherited from Publisher
author.sign_copies()  # Author's own method