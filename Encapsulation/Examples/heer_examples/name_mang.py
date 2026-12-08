class Employee:
    def __init__(self, salary):
        self.__salary = salary

emp = Employee(50000)

print(emp.__dict__)