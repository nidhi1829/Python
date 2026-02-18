score = int(input("Enter ur Score: "))

if score >= 101:
    print("please verify ur grade again")
    exit()

if score >= 90 :
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "B"
else:
    grade = "F"

print("Your Grade acc. to ur Score is", grade)