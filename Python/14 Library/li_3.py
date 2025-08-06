import random

options = ["Rock", "Paper", "Scissors"]


def play_game():
    while True:
        computer_choice = random.choice(options)
        print("\nOptions: Rock, Paper, Scissors")

        user_choice = input("Enter your choice: ").capitalize()

        if user_choice not in options:
            print("Invalid choice. Please choose Rock, Paper, or Scissors.")
            continue

        print(f"Computer chose: {computer_choice}")

        if user_choice == computer_choice:
            print("It's a Draw.")
            print("\n")
        elif (
            (user_choice == "Rock" and computer_choice == "Scissors")
            or (user_choice == "Paper" and computer_choice == "Rock")
            or (user_choice == "Scissors" and computer_choice == "Paper")
        ):
            print("You Win.")
            print("\n")
        else:
            print("You Loose.")
            print("\n")

        replay = input("Do you want to play again? (y/n): ").lower()
        if replay != "y":
            print("\n")
            print("Thanks for playing!")
            break


play_game()
