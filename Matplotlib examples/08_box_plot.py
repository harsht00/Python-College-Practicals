import matplotlib.pyplot as plt
class_a = [55, 60, 62, 65, 67, 70, 72, 75, 80]
class_b = [45, 50, 58, 60, 64, 68, 74, 85, 95]
plt.boxplot([class_a, class_b], labels=["Class A", "Class B"])
plt.title("Marks Distribution: Two Classes")
plt.xlabel("Class")
plt.ylabel("Marks")
plt.show()
