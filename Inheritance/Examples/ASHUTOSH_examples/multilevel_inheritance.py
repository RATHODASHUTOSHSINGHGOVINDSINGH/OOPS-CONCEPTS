class Document:
    def open_doc(self):
        print("Opening document...")

class PDFDocument(Document):
    def read_pdf(self):
        print("Reading PDF contents...")

class EncryptedPDF(PDFDocument):
    def decrypt(self, key):
        print(f"Decrypting PDF using key '{key}'...")

# Demonstration
doc = EncryptedPDF()
doc.open_doc()   # Level 1 (Document)
doc.read_pdf()   # Level 2 (PDFDocument)
doc.decrypt("secret123")  # Level 3 (EncryptedPDF)