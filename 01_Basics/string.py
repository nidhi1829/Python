name = "Nidhi Khandelwal  "
# print(name)

slice_name = name[0:5]
slice_name = name[0:]
slice_name = name[:]
slice_name = name[-1]
slice_name = name[0:16:2]
# print(slice_name)

# print(name.lower())
# print(name.upper())
print(name.strip())
print(name.split())
print(name.find('Khandelwal'))
print(name.count('l'))

order = "I ordered {} cups of {} chai"
chai_type = "Masala"
quantity = 2
print(order.format(quantity, chai_type))

# List to String
names = ["Nidhi", "Duggi", "Harry", "Saloni"]
print(", ".join(names))

for n in names:
    print(n)

a = "Hey Dear, \"My Name is Nidhi Khandelwal\""
print(a)

b = r"Hello World"
print(b)

c = r"c:/user/Nidhi"
print(c)

