def greet(name,msg="Hello"):
    return f"{msg}, {name}!"

def factorial(n):
    return 1 if n<=1 else n*factorial(n-1)

def stats(*args):
    return min(args),max(args),sum(args)/len(args)

print(greet("Alice"))
print(greet("Bob","Hi"))
print(factorial(5))
print(stats(1,2,3,4,5))
square=lambda x:x**2
print(list(map(square,range(1,6))))
