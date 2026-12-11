"""Level: Basic
Task: Perform an operation using if-elif-else."""

a = float(input("First number: "))
b = float(input("Second number: "))
choice = input("Choose +, -, *, /: ")
if choice == "+":
    print("Result:", a + b)
elif choice == "-":
    print("Result:", a - b)
elif choice == "*":
    print("Result:", a * b)
elif choice == "/":
    if b != 0:
        print("Result:", a / b)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid operation")
