"""Level: Intermediate
Task: Print prime numbers up to N."""

limit = int(input("Find primes up to: "))
if limit < 2:
    print("No primes in this range")
else:
    for n in range(2, limit + 1):
        prime = True
        for divisor in range(2, n):
            if n % divisor == 0:
                prime = False
                break
        if prime:
            print(n)
