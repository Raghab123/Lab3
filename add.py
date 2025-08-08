def addition(a,b):
    res = a+b
    print(f"{a}+{b}={res}")

# function call:
addition(2,3)

def multiplication(x,y):
    re = x*y
    return re

print(multiplication(2,3))

# Increment
def increment(a,b):
    a+=1
    b+=1
    return a,b

x,y = increment (2,3)
print(x,y)