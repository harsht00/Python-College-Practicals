import numpy as np

# A small K-nearest-neighbours classification example using NumPy only.
# Each row represents [study_hours, practice_tests].
training_data = np.array([
    [1, 1],
    [2, 1],
    [2, 2],
    [6, 5],
    [7, 6],
    [8, 6]
], dtype=float)

# 0 = Needs more practice, 1 = Ready
labels = np.array([0, 0, 0, 1, 1, 1])

new_student = np.array([5, 4], dtype=float)
k = 3

# Euclidean distance from the new student to every training example.
distances = np.sqrt(np.sum((training_data - new_student) ** 2, axis=1))

nearest_indices = np.argsort(distances)[:k]
nearest_labels = labels[nearest_indices]

# Majority vote among the k nearest examples.
prediction = np.bincount(nearest_labels).argmax()

print("New student's data:", new_student)
print("Distances:", distances)
print("Indices of nearest examples:", nearest_indices)
print("Labels of nearest examples:", nearest_labels)
print("Predicted class:", prediction)

if prediction == 1:
    print("Result: Ready")
else:
    print("Result: Needs more practice")
