fruit = input("Enter the fruit: ")
fruitColor = input("Enter Banana Color: ")

if fruit == "Banana":
    if fruitColor == "Green":
        print("Banana is Unripe.")
    elif fruitColor == "Yellow":
        print("Banana is Ripe")
    elif fruitColor == "Brown":
        print(" Banana is Overripe")

else:
    print("Its different fruit")
