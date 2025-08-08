"""
Understand map() and filter() functions
"""

# print(help(map))

l = [2,3,4,5]

# Increment each value of list by 1

def inc(i):
    return i+1

print(inc(2))


x = map(inc, l)
print(x)

print(list(x))

n = list(range(1,21))

# Filter

# print(help(filter))

f = filter(lambda i:i%2==0, n)

print(list(f))


def check_prime(num):
    c = 0
    for i in range(1, num+1):
        if num%i == 0:
            c+=1

    if c==2:
        return True
    
    else: 
        return False
    

n = list(range(2,21))
    
p = list(filter(check_prime, n))
print(p)