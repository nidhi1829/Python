weather = input("Enter today's weather: ")
activity =  "Nothing"

if weather == "Sunny".lower():
    activity = "Go for a walk"
elif weather == "Rainy".lower():
    activity = "Read a book"
elif weather == "Snowy".lower():
    activity = "Build a snowman"

print(activity)