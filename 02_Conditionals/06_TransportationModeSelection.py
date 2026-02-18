distance = input("Enter the distance")
modeTransportation = "Nothing"

if distance < 3: 
    modeTransportation = "Walk"
elif distance < 15:
    modeTransportation = "Bike"
elif distance > 15:
    modeTransportation = "Car"

print(modeTransportation)