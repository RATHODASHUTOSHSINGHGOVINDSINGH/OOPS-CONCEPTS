class Employee:
    def __init__(self):
        self._salary = 3000

    def display_salary(self):
        print(self._salary)

class HR(Employee):
    def view_salary(self):
        print(self._salary)

emp=Employee()
emp.display_salary()

hr=HR()
hr.view_salary()


