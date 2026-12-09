from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

    def stop(self):
        print("Vehicle stopped")

class Car(Vehicle):
    def start(self):
        print("Car engine started")

class Bike(Vehicle):
    def start(self):
        print("Bike started")

class ElectricVehicle(Vehicle):
    def start(self):
        print("Electric motor started")

car = Car()
bike = Bike()
ev = ElectricVehicle()

car.start()
bike.start()
ev.start()