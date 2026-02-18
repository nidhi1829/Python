password = str(input("Enter the Password: "))

if len(password) < 6:
    strength = "Weak"
elif len(password) < 10:
    strength = "Medium"
elif len(password) > 10:
    strength = "Strong"

print(strength)