"""Level: Basic
Task: Print even numbers in a range."""

start = int(input("Start: "))
end = int(input("End: "))
for n in range(start, end + 1):
    if n % 2 == 0:
        print(n)
