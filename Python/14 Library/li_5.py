import random
import json


def load_words(level):
    with open("words.json") as f:
        words = json.load(f)
    return words[level]


def hangman():
    print("Choose a level: Easy, Medium, Hard")
    level = input("Enter level: ").strip().capitalize()
    words = load_words(level)
    word = random.choice(words)
    guessed = "_" * len(word)
    attempts = 5

    while attempts > 0 and "_" in guessed:
        print(f"Word: {guessed}")
        guess = input("Guess a letter: ").strip().lower()

        if guess in word:
            new_guessed = ""
            for c in word:
                if c == guess or c in guessed:
                    new_guessed += c
                else:
                    new_guessed += "_"
            guessed = new_guessed
        else:
            attempts -= 1
            print(f"Wrong guess! Attempts left: {attempts}")

    if "_" not in guessed:
        print(f"You win! Word was: {word}")
    else:
        print(f"You lose! Word was: {word}")


hangman()
