#singal inheritance
class A:
    def show(self):
        print("Hello")
class B(A):
    def display(self):
        print("janvi")
        
obj = B()
obj.show()
obj.display()

print("######################################")


#multiple inheritance

class A:
    def show(Self):
        print("parent class A")
class B:
    def display(self):
        print("parent class B")
class C(A,B):
    def child(self):
        print("child class C")

obj = C()
obj.show()
obj.display()
obj.child()

print("#######################################")
#multileval inheritance

class A:
    def show(self):
        print("class A")
class B(A):
    def display(self):
        print("class B")
class C(B):
    def print_data(self):
        print("class C")
obj =C()
obj.show()
obj.display()
obj.print_data()

print("#########################################")
#hirarchical inheritance
class A:
    def show(self):
        print("class A")
class B(A):
    def display(self):
        print("class B")
class C(A):
    def print_data(self):
        print("class C")
        
obj1= B()
obj.show()
obj.display()

obj2 =C()
obj.show()
obj.print_data()

print("#####################################")

#hybrid inheritance

class A:
    def show(self):
        print("class A")
class B(A):
    def display(self):
        print("class B")
class C(A):
    def print_data(self):
        print("class C")
class D(B,C):
    def child(self):
        print("class D")

obj =D()
obj.show()
obj.display()
obj.print_data()
obj.child()

print("#####################################")

#method overriding
class A:
    def show(self):
        print("parent class")
class B(A):
    def display(self):
        print("child class")

obj =B()
obj.display()


print("#########################################")

#MRO(method resolution order)
class A:
    def show(self):
        print("class A")
class B:
    def show(self):
        print("class B")
class C(B,A):
    pass

obj =B()
obj.show()

print("############################################")

#super() method
class A:
    def show(self):
        print("this is a class A")
class B(A):
    def show(self):
        super().show()
        print("this is a class B")

obj = B()
obj.show()
