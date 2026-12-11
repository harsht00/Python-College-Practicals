"""Level: Difficult
Task: Calculate total, percentage and result for multiple subjects."""

subjects = int(input("Number of subjects: "))
total = 0
valid = True
if subjects <= 0:
    print("Invalid subject count")
else:
    for i in range(1, subjects + 1):
        marks = float(input(f"Marks for subject {i}: "))
        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100")
            valid = False
            break
        total += marks
    if valid:
        percentage = total / subjects
        print("Total:", total)
        print(f"Percentage: {percentage:.2f}%")
        if percentage >= 75:
            print("Distinction")
        elif percentage >= 60:
            print("First class")
        elif percentage >= 40:
            print("Pass")
        else:
            print("Fail")
