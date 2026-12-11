from abc import ABC,abstractmethod
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass
    
class Dog(Animal):
    def sound(self):
        print("Dog barks")

obj= Dog ()
obj.sound()


#abstract method

from abc import ABC, abstractmethod

class Animal(ABC):  #abstract class
    @abstractmethod
    def sound(self): #abstract method
        pass
    
class cat(Animal): 
    def sound(self):  #implement abstract method
        print("meow")
        
cat().sound()