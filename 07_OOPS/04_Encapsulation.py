class Car:
    def __init__(self, brand, model):
        self.__brand = brand
        self.model = model

    def set_brand(self, value):
        self.__brand = value

    def get_brand(self):
        return self.__brand + "!"

    def fullName(self):
        return f"{self.__brand} {self.model}" 
    
class ElectricCar(Car):
    def __init__(self, brand, model, batterySize):
        super().__init__(brand, model)
        self.batterySize = batterySize

myTesla = ElectricCar("","Model S", "85KWH")
myTesla.set_brand("Tesla")
print(myTesla.get_brand())
print(myTesla.model)
print(myTesla.batterySize)
print(myTesla.fullName())