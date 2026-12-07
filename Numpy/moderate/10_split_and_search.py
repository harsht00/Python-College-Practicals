import numpy as np

values = np.arange(10, 110, 10)

left, middle, right = np.split(values, 3)
print("Original array:", values)
print("First split:", left)
print("Second split:", middle)
print("Third split:", right)

print("\nPositions where values are greater than 50:", np.where(values > 50))
print("Position of value 80:", np.where(values == 80)[0])
print("Does the array contain 70?", np.any(values == 70))
print("Are all values positive?", np.all(values > 0))
