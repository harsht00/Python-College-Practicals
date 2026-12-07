import numpy as np

first = np.array([[1, 2, 3], [4, 5, 6]])
second = np.array([[7, 8, 9], [10, 11, 12]])

print("Vertical stacking:")
print(np.vstack((first, second)))

print("\nHorizontal stacking:")
print(np.hstack((first, second)))

print("\nConcatenate along rows:")
print(np.concatenate((first, second), axis=0))

print("\nConcatenate along columns:")
print(np.concatenate((first, second), axis=1))
