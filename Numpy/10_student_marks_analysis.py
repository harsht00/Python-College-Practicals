import numpy as np

student_names = np.array(["Asha", "Ravi", "Neha", "Kabir"])
marks = np.array([78, 92, 85, 67])

print("Student marks analysis")
print("----------------------")

for name, mark in zip(student_names, marks):
    print(name, "scored", mark)

print("\nClass average:", round(np.mean(marks), 2))
print("Highest mark:", np.max(marks))
print("Lowest mark:", np.min(marks))

# Find the name of the student with the highest mark
top_index = np.argmax(marks)
print("Top student:", student_names[top_index])
