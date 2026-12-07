import numpy as np

values = np.array([12, 45, 67, 23, 89, 34, 90, 56, 11, 72])

print("Original values:", values)
print("Values above 50:", values[values > 50])
print("Values between 30 and 70:", values[(values >= 30) & (values <= 70)])
print("Even values:", values[values % 2 == 0])
print("Values below 25 or above 80:", values[(values < 25) | (values > 80)])

# Replace every value below 30 with 30.
updated = values.copy()
updated[updated < 30] = 30
print("After replacing values below 30:", updated)
