import numpy as np

# Analyse marks of 6 students in 4 subjects.
marks = np.array([
    [78, 85, 92, 74],
    [88, 79, 84, 90],
    [65, 72, 70, 68],
    [91, 95, 89, 93],
    [76, 81, 78, 80],
    [84, 87, 91, 86]
])

subject_names = np.array(["Python", "DBMS", "DSA", "Networking"])

print("Marks table:\n", marks)
print("\nAverage marks in each subject:", np.mean(marks, axis=0))
print("Average marks of each student:", np.mean(marks, axis=1))
print("Highest mark in each subject:", np.max(marks, axis=0))
print("Student with highest overall average (row index):", np.argmax(np.mean(marks, axis=1)))
print("Subject with lowest average:", subject_names[np.argmin(np.mean(marks, axis=0))])
