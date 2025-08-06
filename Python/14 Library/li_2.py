import random

number = random.randint(1, 10)
attempts = 3

print("I'm thinking of a number between 1 and 10. You have 3 attempts!")

for i in range(attempts):
    guess = int(input(f"Attempt {i + 1}: Enter your guess: "))

    if guess == number:
        print("You Win.")
        break
    else:
        if guess < number:
            print("Incorrect!! Guess higher number.")
        else:
            print("Incorrect!! Guess lower number.")
else:
    print(f"You Loose. Number was {number}.")
