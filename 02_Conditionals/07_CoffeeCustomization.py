order = str(input("Enter the order size: "))
extra_shot = False

if extra_shot:
    coffee = order + " Coffee with an extra shot"
else:
    coffee = order + " Coffee"

print("Order:", coffee)