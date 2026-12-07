import numpy as np

numbers = np.arange(1, 25)

matrix = numbers.reshape(4, 6)
print("4 x 6 matrix:\n", matrix)
print("\nTranspose (6 x 4):\n", matrix.T)

reshaped = matrix.reshape(2, 3, 4)
print("\nReshaped into 2 x 3 x 4:")
print(reshaped)
print("Shape:", reshaped.shape)
