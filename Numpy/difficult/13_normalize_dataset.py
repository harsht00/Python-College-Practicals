import numpy as np

# Rows are students; columns are subject scores.
data = np.array([
    [70, 800, 35],
    [80, 600, 40],
    [90, 900, 45],
    [60, 500, 30],
    [85, 750, 42]
], dtype=float)

# Min-max normalization scales each column to the range 0..1.
column_min = np.min(data, axis=0)
column_max = np.max(data, axis=0)
normalized = (data - column_min) / (column_max - column_min)

print("Original dataset:\n", data)
print("\nColumn minimums:", column_min)
print("Column maximums:", column_max)
print("\nNormalized dataset:\n", normalized)
print("New column minimums:", np.min(normalized, axis=0))
print("New column maximums:", np.max(normalized, axis=0))
