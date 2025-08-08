"""Create a function sum_numbers(*args) that accepts any number of numeric arguments and returns
their sum.Test it with 2, 3, and 5 numbers."""

def sum_numbers(*args):
    return sum(args)

# Test with 2 numbers
print(sum_numbers(4, 6))           # Output: 10

# Test with 3 numbers
print(sum_numbers(1, 2, 3))        # Output: 6

# Test with 5 numbers
print(sum_numbers(10, 20, 30, 40, 50))  # Output: 150