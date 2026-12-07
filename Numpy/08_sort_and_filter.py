import numpy as np

numbers = np.array([45, 12, 78, 23, 56, 9])

print("Original:", numbers)
print("Sorted:", np.sort(numbers))

# A condition creates a True/False result for each element
print("Numbers greater than 30:", numbers[numbers > 30])
print("Even numbers:", numbers[numbers % 2 == 0])
