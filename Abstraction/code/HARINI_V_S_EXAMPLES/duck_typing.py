class Dog:
    def sound(self):
        print("Dog barks")

class Cat:
    def sound(self):
        print("Cat Meows")

class Duck:
    def sound(self):
        print("Duck quacks")

def make_sound(animal):
    animal.sound()

make_sound(Dog())
make_sound(Cat())
make_sound(Duck())