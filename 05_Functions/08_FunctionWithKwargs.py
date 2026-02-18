def print_Kwargs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_Kwargs(name="Nidhi", power="Lazer")
print_Kwargs(name="Nidhi", power="Lazer", cartoon="Doraemon")
print_Kwargs(power="Lazer")
print_Kwargs(name="Nidhi")