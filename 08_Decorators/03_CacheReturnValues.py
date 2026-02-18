import time

def cache(func):
    cacheValue = {}
    print(cacheValue)
    def wrapper(*args):
        if args in cacheValue:
            return cacheValue[args]
        result = func(*args)
        cacheValue[args] = result
        return result
    return wrapper

@cache
def longRunningFunc(a, b):
    time.sleep(4)
    return a + b

print(longRunningFunc(2, 3))
print(longRunningFunc(2, 3))
print(longRunningFunc(4, 3))