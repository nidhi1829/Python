pet = str(input("Enter the Pet Name: "))
age = int(input("Enter the Age: "))

if pet == "Dog".lower():
    if age < 2:
        print("Puppy Food")
    else:
        print("Adult Food")
elif pet == "Cat".lower():
    if age > 5:
        print("Senior Cat Food")
    else:
        print("Junior Food")