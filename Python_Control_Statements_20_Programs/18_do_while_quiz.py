"""Level: Difficult
Task: Quiz loop that runs once and repeats if requested."""

score = 0
while True:
    print("\nWhich keyword is used to loop over a sequence?")
    print("a) if   b) for   c) def")
    answer = input("Answer: ").lower()
    if answer == "b":
        print("Correct")
        score += 1
    else:
        print("Incorrect; answer is b")
    again = input("Play another round? yes/no: ").lower()
    if again != "yes":
        break
print("Score:", score)
