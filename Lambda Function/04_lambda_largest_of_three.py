# Basic to intermediate: find the largest of three values
largest = lambda a, b, c: a if a >= b and a >= c else (b if b >= c else c)

x = int(input("First number: "))
y = int(input("Second number: "))
z = int(input("Third number: "))
print("Largest:", largest(x, y, z))
