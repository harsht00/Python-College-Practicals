# Difficult: combine filter(), map(), sorted() and lambda
students = [
    {"name": "Harsh", "marks": 82},
    {"name": "Swaraj", "marks": 37},
    {"name": "Pravin", "marks": 91},
    {"name": "Om", "marks": 56},
    {"name": "Aarav", "marks": 74}
]

# Keep only students who passed.
passed_students = list(filter(lambda student: student["marks"] >= 40, students))

# Convert each record into a readable result string.
result_lines = list(map(
    lambda student: f'{student["name"]}: {student["marks"]} marks',
    passed_students
))

# Sort the passed students from highest to lowest marks.
ranked_students = sorted(passed_students, key=lambda student: student["marks"], reverse=True)

print("Passed student report:")
for rank, student in enumerate(ranked_students, start=1):
    print(f'{rank}. {student["name"]} - {student["marks"]}')

print("\nFormatted records:", result_lines)
