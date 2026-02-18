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