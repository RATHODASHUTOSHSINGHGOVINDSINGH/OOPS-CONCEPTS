from abc import ABC, abstractmethod

class Document(ABC):

    @staticmethod
    @abstractmethod
    def validate():
        pass

class PDF(Document):
    @staticmethod
    def validate():
        print("Validating PDF document")

class Word(Document):
    @staticmethod
    def validate():
        print("Validating word document")

PDF.validate()
Word.validate()