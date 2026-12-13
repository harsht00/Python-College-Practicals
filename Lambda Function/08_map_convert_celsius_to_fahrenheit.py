# Intermediate: use map() with lambda
celsius_values = [0, 10, 20, 25, 30, 37]

fahrenheit_values = list(map(lambda c: (c * 9 / 5) + 32, celsius_values))

print("Celsius:", celsius_values)
print("Fahrenheit:", fahrenheit_values)
