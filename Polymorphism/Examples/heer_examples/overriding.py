class Employee:

    def work(self):
        print("Employee performs general work")


class Developer(Employee):

    def work(self):
        print("Developer writes code")


class Tester(Employee):

    def work(self):
        print("Tester tests applications")


emp1 = Developer()
emp2 = Tester()

emp1.work()
emp2.work()