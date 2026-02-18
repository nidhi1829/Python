result = 1 / 3.02
print(result)
print(2 ** 100)
print(1 == 2 < 3)

import math
print(math.trunc(2.8))
print(math.floor(3.5))

print(oct(64))
print(hex(64))
print(bin(64))
print(int(6.4))
print(int('64'))
print(int('64', 8))
print(int('64', 16))
print(int('10000', 2))
print()

import random 
print(random.random())
print(random.randint(1,100))

l1 = ['Nidhi', 'Harry', 'Saloni']
print(random.choice(l1))
# print(random.shuffle(l1)) # give none
# list.sort(), list.append(), list.extend(), list.reverse(), set.add(), dict.update(), random.shuffle(l1) that's also return none
# Functions that modify an object in-place usually return None.
print(l1)

print(0.1+0.1+0.1)
print(0.1+0.1+0.1-0.3)

from decimal import Decimal
result = (Decimal('0.1') + Decimal('0.1') + Decimal('0.1'))
print(result)

import math
print(math.isclose(0.1+0.1+0.1, 0.3))

print(type({}))
print(type(()))
print(type([]))
print(type(True))
print(type(False))