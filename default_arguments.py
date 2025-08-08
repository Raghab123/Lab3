# concept of default arguments in python:

def display(a=10,b=20,c=30): 
    #def display(a=10,b=20,c=30): This is the default arguments 
    print(f"a={a}, b={b}, c={c}")

display(2,3, "hello")
# Actual arguments override default arguments

display()

display("hello")