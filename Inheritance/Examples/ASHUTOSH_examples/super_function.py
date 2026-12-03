class Product:
    def __init__(self, product_id, price):
        self.product_id = product_id
        self.price = price

class DigitalBook(Product):
    def __init__(self, product_id, price, file_size_mb, format_type):
        # Call base constructor to initialize shared fields
        super().__init__(product_id, price)
        self.file_size_mb = file_size_mb
        self.format_type = format_type

    def get_info(self):
        return f"ID: {self.product_id} | Price: ${self.price} | Size: {self.file_size_mb}MB ({self.format_type})"

# Demonstration
 
ebook = DigitalBook("B-9021", 14.99, 12, "EPUB")
print(ebook.get_info())