def factorialNo(num):
    if num == 0:
        return 1
    else:    
        return num * factorialNo(num - 1)
    
print(factorialNo(3))