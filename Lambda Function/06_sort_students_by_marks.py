# Intermediate: sort records by marks using a lambda key
students = [
    ("Harsh", 82),
    ("Swaraj", 74),
    ("Pravin", 91),
    ("Om", 68)
]

students_sorted = sorted(students, key=lambda student: student[1], reverse=True)

for name, marks in students_sorted:
    print(name, ":", marks)
