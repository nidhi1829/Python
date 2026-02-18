class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

myCar = Car("Toyota", "Corolla") 
print(myCar.brand)
print(myCar.model)

myNewCar = Car("Tata", "Safari")
print(myNewCar.brand)
print(myNewCar.model)