def add(*args):
    print(type(args))
    print(sum(args))
    for i in args:
        print(i)

# Multiple arguments pass garna *args use garera tuple ko form ma pass hunxa. 

add(2,3,4,5)


# Use of **
# Multiple keyword arguments pass garna dictionary ko form ma pass garne

# def display(name, age, address):
#     print(name, age, address)


def display(**kwargs):
    print(type(kwargs))
    print(kwargs.items())


display(age=10, name="Ram", address="Kathmandu")