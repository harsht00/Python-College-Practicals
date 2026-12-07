import numpy as np

A = np.array([[2, 4], [1, 3]])
B = np.array([[5, 2], [6, 1]])

print("A + B:\n", A + B)
print("\nA - B:\n", A - B)
print("\nElement-wise multiplication:\n", A * B)
print("\nMatrix multiplication:\n", A @ B)
print("\nTranspose of A:\n", A.T)
print("\nDeterminant of A:", np.linalg.det(A))
