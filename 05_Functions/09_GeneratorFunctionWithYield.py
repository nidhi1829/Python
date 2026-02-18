def evenGenerator(num):
    for i in range(2,num+1, 2):
        yield i   

for n in evenGenerator(10):
    print(n)