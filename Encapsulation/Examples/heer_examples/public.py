class Student:
    def __init__(self, name):
        self.name = name

student1 = Student("Heer")

# Accessing public attribute
print(student1.name)

# Modifying public attribute
student1.name = "Rahul"

print(student1.name)