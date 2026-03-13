dict = {"first":"Nidhi", "last":"Khandelwal", "age": 20}
print(dict["first"])
print(dict.get("last"))

for d in dict:
    print(d)

for key,value in dict.items():
    print(key,value)

print(len(dict))
dict["Gender"] = "Female"
# print(dict)

# print(dict.pop("last"))
# print(dict.popitem())
# print(dict)

# del dict["first"]
print(dict)

squared_num = {x: x**2 for x in range(6)}
print(squared_num)
squared_num.clear()
print(squared_num)

keys = ["Nidhi", "Saloni", "Harry"]
default_value = "Khandelwal"
new_dict = dict.fromkeys(keys, default_value)
print(new_dict)

new_dict = dict.fromkeys(keys, keys)
print(new_dict)