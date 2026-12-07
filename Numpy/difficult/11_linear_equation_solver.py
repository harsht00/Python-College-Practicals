import numpy as np

# Solve:
# 2x +  y + z = 10
#  x + 3y + 2z = 18
# 3x +  y + 4z = 20

A = np.array([
    [2, 1, 1],
    [1, 3, 2],
    [3, 1, 4]
], dtype=float)

b = np.array([10, 18, 20], dtype=float)

solution = np.linalg.solve(A, b)

print("Solution [x, y, z]:", solution)
print("Check by multiplying A @ solution:", A @ solution)
print("Original right-hand side:", b)
