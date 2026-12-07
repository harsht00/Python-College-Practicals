import numpy as np

scores = np.array([45, 78, 45, 90, 67, 78, 88, 90, 56])

print("Original scores:", scores)
print("Sorted scores:", np.sort(scores))
print("Unique scores:", np.unique(scores))
print("Unique scores and their counts:", np.unique(scores, return_counts=True))

# Indices that would sort the original array.
print("Sorting index order:", np.argsort(scores))
