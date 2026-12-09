from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def cal_salary(self):
        pass

    def display(self):
        print("Employee Name:", self.name)

class FullTimeEmployee(Employee):
    def cal_salary(self):
        return 45000

class PartTimeEmployee(Employee):
    def cal_salary(self):
        return 20000

#object creation
emp1 = FullTimeEmployee("Harini")
emp2 = PartTimeEmployee("Anu")

emp1.display()
print("Salary:", emp1.cal_salary())

emp2.display()
print("Salary:", emp2.cal_salary())