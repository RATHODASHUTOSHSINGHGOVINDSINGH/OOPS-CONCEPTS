from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, name: str):
        self.name = name

    # Concrete method: shared by all employees
    def clock_in(self) -> str:
        return f"{self.name} clocked in for the shift."

    @abstractmethod
    def calculate_pay(self) -> int:
        pass


class Intern(Employee):
    def calculate_pay(self) -> int:
        return 10000


intern = Intern("Kabir")
print(intern.clock_in())              # Inherited concrete method
print("Stipend: ₹", intern.calculate_pay())