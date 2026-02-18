age = int(input("Enter ur Age: "))

if age<0 :
    print("Invalid Age")
else:
    if age == 0:
       print("You just Born ")
    elif age<13:
       print("You are a Child")
    elif age < 20:
       print("You are a Teenager")
    elif age < 60:
       print("You are a Adult")
    elif age >= 60:
       print("You are Senior")
