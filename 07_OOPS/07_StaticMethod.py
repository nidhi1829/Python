class Car:
    totalCar = 0

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        Car.totalCar += 1

    def fullName(self):
        return f"{self.brand} {self.model}" 
    
    def fuelType(self):
        return "Petrol or Diesel"
    
    @staticmethod 
    def generalDescription():
        return "Cars are means of transport"
    
class ElectricCar(Car):
    def __init__(self, brand, model, batterySize):
        super().__init__(brand, model)
        self.batterySize = batterySize
    def fuelType(self):
        return "Electric Charge"
    
myTesla = ElectricCar("Tata","Model S", "85KWH")
safari = Car("Tata", "Safari")
Car("Tata", "Nexon")

# print(safari.generalDescription()) #object can't be access the static method
print(Car.generalDescription())