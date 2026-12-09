from abc import ABC, abstractmethod

class Employee(ABC):

    @abstractmethod
    def work(self):
        print("Employee is working")

class Developer(Employee):

    def work(self):
        super().work()
        print("Developer writes code")

dev = Developer()
dev.work()