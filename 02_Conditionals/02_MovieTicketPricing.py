age = int(input("Enter ur Age: "))
day = input("Enter the Day: ")

price = 12 if age >= 18 else 8
print(price)

if day == "Wednesday":
    price -= 2
    print("Your discount on Wednesday is $", price)
else:
    print("There is no discount on this Day")