#public
class Student:
    def __init__(self):
        self.name ="Harini" #public variable

    def display(self): #public method
        print(self.name)
std = Student()
print(std.name)
std.display()


