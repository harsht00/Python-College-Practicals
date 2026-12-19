import matplotlib.pyplot as plt
study_hours = [1, 2, 3, 4, 5, 6, 7]
marks = [40, 48, 55, 65, 72, 83, 90]
plt.scatter(study_hours, marks)
plt.title("Study Hours vs Exam Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.grid(True)
plt.show()
