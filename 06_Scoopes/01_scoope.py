# username = "Nidhi"

# def func():
#     # username = "NK"
#     print(username)

# print(username)
# func() 

x = 99
# def func2(y):
#     z = x + y
#     return z

# result = func2(1)
# print(result)

# def func3():
#     # global x
#     x = 12
 
# func3()
# print(x)

# def f1():
#     x = 88
#     def f2():
#         print(x)
#     return f2
# result = f1()
# # print(result) 
# result() 

def Nidhi(n):
    def actual(x):
        return x ** n 
    return actual 

p = Nidhi(2)
q = Nidhi(3)

print(p(3))
print(q(4))