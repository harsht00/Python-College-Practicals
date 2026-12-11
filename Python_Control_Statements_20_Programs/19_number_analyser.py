"""Level: Difficult
Task: Count positive, negative, zero, even and odd numbers."""

count = int(input("How many numbers? "))
positive = negative = zero = even = odd = 0
if count <= 0:
    print("Enter a positive count")
else:
    for i in range(1, count + 1):
        n = int(input(f"Number {i}: "))
        if n > 0:
            positive += 1
        elif n < 0:
            negative += 1
        else:
            zero += 1
        if n % 2 == 0:
            even += 1
        else:
            odd += 1
    print("Positive:", positive, "Negative:", negative, "Zero:", zero)
    print("Even:", even, "Odd:", odd)
