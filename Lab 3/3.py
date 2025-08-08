# 3. Create a function power(base, exponent=2) that returns the result of base raised to the power of
# exponent.Demonstrate it with and without the exponent argument.

def power(base, exponent=2):
    return base ** exponent

# Demonstrate with default exponent
print(power(5))        # Output: 25

# Demonstrate with custom exponent
print(power(2, 3))     # Output: 8