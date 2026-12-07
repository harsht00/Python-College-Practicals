import numpy as np

numbers = np.arange(1, 13)

print("Original 1D array:")
print(numbers)

# Arrange 12 values into 3 rows and 4 columns
matrix = numbers.reshape(3, 4)

print("\nReshaped into 3 rows and 4 columns:")
print(matrix)
