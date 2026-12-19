import matplotlib.pyplot as plt
marks = [45, 52, 56, 60, 61, 65, 67, 69, 72, 74, 75, 78, 80, 82, 85, 88, 90, 92, 95, 98]
plt.hist(marks, bins=5, edgecolor="black")
plt.title("Distribution of Exam Marks")
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.show()
