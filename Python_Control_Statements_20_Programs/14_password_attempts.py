"""Level: Intermediate
Task: Allow only three password attempts."""

correct = "mca2026"
attempts = 3
while attempts > 0:
    entered = input("Enter password: ")
    if entered == correct:
        print("Access granted")
        break
    attempts -= 1
    if attempts > 0:
        print("Wrong password. Attempts left:", attempts)
    else:
        print("Account locked")
