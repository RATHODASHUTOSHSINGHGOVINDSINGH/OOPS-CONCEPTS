class Employee:
    def __init__(self, salary):
        self.__salary = salary

    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
            print("Salary updated successfully")
        else:
            print("Invalid salary")

    def get_salary(self):
        return self.__salary


emp = Employee(50000)

emp.set_salary(60000)
print(emp.get_salary())

emp.set_salary(-1000)