class Employee:
    company = "TCS"

    def __init__(self, name):
        self.name = name

    #instance method
    def display(self):
        print("Employee:", self.name)

    #class method
    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company

#creating objects
e1 = Employee("Harini")
e2 = Employee("Rama")

e1.display()

#changing company name
Employee.change_company("Relevance Lab")

print(Employee.company)
print(e1.company)
print(e2.company)