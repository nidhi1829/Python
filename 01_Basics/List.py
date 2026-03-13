mylist1 = [1,2,3]
mylist2 = mylist1

print(mylist1 is mylist2)

p1 = [1,2,3]
p2 = p1 # reassignment
p2 = [1,2,3] # mutation -> modifies existing object
p1[0] = 29
print(p1)
print(p2)

l1 = [1,2]
l2 = l1 
l1[0] = 29
print(l1)
print(l2)

import copy
h1 = [[1,2],[3,4]]
# h2 = copy.copy(h1)
# h2[0][0] = 9
# print(h1)
# print(h2)

h2 = copy.deepcopy(h1)
h2[0][0] = 9
print(h1)
print(h2)

lists = ["Black", "Green", "White", "Blue", "Orange", "Yellow"]
print(lists[3])
print(lists[-1])
lists[3] = "SkyBlue"
print(lists)

# lists[1:2] = "Green"
# print(lists)

# lists[1:2] = ["Green"]
# print(lists)

# print(len(lists))

print(lists[1:1])

lists[1:3] = ("Nidhi", "khandelwal")
print(lists)

lists[1:3] = []
print(lists)

lists.append("Icecream")
print(lists)

lists.pop()
print(lists)

lists.remove("SkyBlue")
print(lists)

lists.insert(1, "me")
print(lists)

lists_copy = lists.copy()
print(lists is lists_copy)

squared_num = [x**2 for x in range(10)]
print(squared_num)

squared_num = [x**3 for x in range(10)]
print(squared_num)