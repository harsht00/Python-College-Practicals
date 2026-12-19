import matplotlib.pyplot as plt
subjects = ["Python", "DBMS", "DSA", "Networking"]
marks = [85, 78, 92, 74]
plt.barh(subjects, marks)
plt.title("Student Marks by Subject")
plt.xlabel("Marks")
plt.ylabel("Subject")
plt.show()
