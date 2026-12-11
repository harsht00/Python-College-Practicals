"""Level: Basic
Task: Keep adding numbers until zero is entered."""

total = 0
n = int(input("Enter number (0 to stop): "))
while n != 0:
    total += n
    n = int(input("Enter another number (0 to stop): "))
print("Total:", total)
