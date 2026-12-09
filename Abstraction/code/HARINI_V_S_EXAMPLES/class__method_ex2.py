class Employee:
    company = "ABC Technologies"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    #Instance method
    def display(self):
        print("Employee:", self.name)
        print("Salary:",self.salary)

        #class method
        @classmethod
        def change_company(cls, new_company):
            cls.company = new_company

        #static method
        @staticmethod
        def is_valid_salary(salary):
            return salary > 0

#creating an object
emp1 = Employee("Harini",90000)

#Instance method
emp1.display()


