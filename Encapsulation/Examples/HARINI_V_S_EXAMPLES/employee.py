class Employee:
    def __init__(self,name,emp_id,salary):
        self.name =name
        self._emp_id = emp_id
        self.__salary=salary

    #getter
    @property
    def salary(self):
        return self.__salary

    #setter
    @salary.setter
    def salary(self, amount):
        if amount>0:
            self.__salary = amount
            print("salary updates successfully")
        else:
            print("Invalid salary amount")

    def display(self): #details
        print("Emp name:",self.name)
        print("Emp ID",self._emp_id)
        print("Emp salary",self.__salary)

#object creation
emp=Employee("Harini",101,3000)

#employee details
emp.display()

#updating salary
emp.salary=40000

#updated salary
print("Updated salary", emp.salary)

#invalid - error
emp.salary = -5000