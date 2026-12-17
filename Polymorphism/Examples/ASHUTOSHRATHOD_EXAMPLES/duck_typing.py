 

class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

class Duck:
    def speak(self):
        return "Quack!"

def make_sound(animal):
    # Works for any object that has a .speak() method
    print(animal.speak())

for creature in [Dog(), Cat(), Duck()]:
    make_sound(creature)