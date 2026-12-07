
from abc import ABC, abstractmethod

class vehicle(ABC):
    @abstractmethod
    def start(self):  #this class forces the methods related to vehicles to have start()
         pass
    
class car(vehicle):
    def start(self):
        print("car starts using key")

class bike(vehicle):
    def start(self):
        print("bike starts using key")


car=car()
bike = bike()

car.start()
bike.start()
