"""Given a list of temperatures in Celsius [36.5, 37.0, 39.2, 35.6, 38.7],convert them to Fahrenheit
using map(),Filter out those above 100°F using filter()."""


celsius = [36.5, 37.0, 39.2, 35.6, 38.7]
fahrenheit = list(map(lambda c: c * 9/5 + 32, celsius))
below_100 = list(filter(lambda f: f <= 100, fahrenheit))

print("Fahrenheit:", fahrenheit)
print("Below or equal to 100°F:", below_100)