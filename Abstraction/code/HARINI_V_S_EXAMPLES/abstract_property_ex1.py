class Student:
    @property
    def name(self):
        return "Harini"
s = Student()

# here we use s.name instead of s.name()
# creates a property to access a method like an attribute
print(s.name)
