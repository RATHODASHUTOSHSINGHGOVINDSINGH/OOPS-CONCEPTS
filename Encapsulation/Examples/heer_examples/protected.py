class Employee:
    def __init__(self, name, salary):
        self.name = name
        self._salary = salary

emp = Employee("John", 40000)

# Accessing protected attribute
print(emp._salary)

# Modifying protected attribute
emp._salary = 50000

print(emp._salary)