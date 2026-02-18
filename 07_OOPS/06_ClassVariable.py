class Car:
    totalCar = 0

    def __init__(self, brand, model):
        self.__brand = brand
        self.model = model
        Car.totalCar += 1

    def set_brand(self, value):
        self.__brand = value

    def get_brand(self):
        return self.__brand + "!"

    def fullName(self):
        return f"{self.__brand} {self.model}" 
    
    def fuelType(self):
        return "Petrol or Diesel"
    
class ElectricCar(Car):
    def __init__(self, brand, model, batterySize):
        super().__init__(brand, model)
        self.batterySize = batterySize
    def fuelType(self):
        return "Electric Charge"
    
myTesla = ElectricCar("","Model S", "85KWH")
myTesla.set_brand("Tesla")
print(myTesla.get_brand())
print(myTesla.fuelType())

safari = Car("", "Safari")
safari.set_brand("Tata")
print(safari.get_brand())
print(safari.fuelType())

safari2 = Car("", "Nexon")
safari2.set_brand("Tata")
print(safari2.get_brand())
print(safari2.fuelType())

print(Car.totalCar)