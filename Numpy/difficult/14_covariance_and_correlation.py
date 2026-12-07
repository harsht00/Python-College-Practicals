import numpy as np

# Three variables measured across five observations.
study_hours = np.array([1, 2, 3, 4, 5], dtype=float)
practice_tests = np.array([1, 1, 2, 3, 4], dtype=float)
exam_scores = np.array([45, 50, 60, 72, 85], dtype=float)

dataset = np.vstack((study_hours, practice_tests, exam_scores))

print("Rows: study hours, practice tests, exam scores")
print("\nCovariance matrix:\n", np.cov(dataset))
print("\nCorrelation matrix:\n", np.corrcoef(dataset))
print("\nCorrelation of study hours with exam scores:",
      np.corrcoef(study_hours, exam_scores)[0, 1])
