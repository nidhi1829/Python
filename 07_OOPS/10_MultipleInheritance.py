class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def fullName(self):
        return f"{self.brand} {self.__model}" 
    
    def fuelType(self):
        return "Petrol or Diesel"
    
class Battery:
    def batteryInfo(self):
        return "Battery Class"

class Engine:
    def engineInfo(self):
        return "Engine Class"

class ElectricCar(Battery, Engine, Car):
    pass

myNewTesla = ElectricCar("Tesla", "Model S")
print(myNewTesla.engineInfo())
print(myNewTesla.batteryInfo())