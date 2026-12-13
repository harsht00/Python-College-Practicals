import random
secret = random.randint(1, 20)
attempts = 5

while attempts > 0:
    guess = int(input("Guess a number from 1 to 20: "))
    if guess == secret:
        print("Correct!")
        break
    elif guess < secret:
        print("Too low")
    else:
        print("Too high")
    attempts -= 1

if attempts == 0:
    print("The number was:", secret)
