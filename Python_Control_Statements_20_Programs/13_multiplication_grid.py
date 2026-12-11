"""Level: Intermediate
Task: Use nested for loops and conditions."""

size = int(input("Grid size (1-10): "))
if 1 <= size <= 10:
    for row in range(1, size + 1):
        for col in range(1, size + 1):
            print(f"{row*col:4}", end="")
        print()
else:
    print("Invalid size")
