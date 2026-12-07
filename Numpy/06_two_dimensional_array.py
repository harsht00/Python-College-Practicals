import numpy as np

# A 2D array can be thought of as a table
marks = np.array([
    [80, 85, 90],
    [70, 75, 88],
    [92, 89, 95]
])

print("Marks table:")
print(marks)

print("First row:", marks[0])
print("Second student's first mark:", marks[1, 0])
print("Number of rows and columns:", marks.shape)
