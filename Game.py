import random

# -------------------------------
# Game 1: Guess the Number
# -------------------------------


def guess_number():
    number = random.randint(1, 10)
    attempts = 0

    print("\n🎯 Guess the number between 1 and 10")

    while True:
        guess = input("Enter your guess (or 'exit' to quit): ")

        if guess.lower() == "exit":
            print("Exiting Guess the Number...\n")
            break

        if not guess.isdigit():
            print("Please enter a valid number.")
            continue

        guess = int(guess)
        attempts += 1

        if guess == number:
            print(f"Correct! You guessed it in {attempts} attempts.\n")
            break
        elif guess < number:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")


# -------------------------------
# Game 2: Rock Paper Scissors
# -------------------------------
def rock_paper_scissors():
    choices = ["rock", "paper", "scissors"]

    print("\n✊✋✌ Rock Paper Scissors Game")

    while True:
        user = input(
            "Enter rock, paper, scissors (or 'exit' to quit): ").lower()

        if user == "exit":
            print("Exiting Rock Paper Scissors...\n")
            break

        if user not in choices:
            print("Invalid choice! Try again.")
            continue

        computer = random.choice(choices)
        print(f"Computer chose: {computer}")

        if user == computer:
            print("It's a tie!")
        elif (
            (user == "rock" and computer == "scissors") or
            (user == "paper" and computer == "rock") or
            (user == "scissors" and computer == "paper")
        ):
            print("You win!")
        else:
            print("You lose!")


# -------------------------------
# Main Menu
# -------------------------------
while True:
    print("==== 🎮 Simple Game Hub ====")
    print("1. Guess the Number")
    print("2. Rock Paper Scissors")
    print("3. Exit")

    choice = input("Choose a game: ")

    if choice == "1":
        guess_number()
    elif choice == "2":
        rock_paper_scissors()
    elif choice == "3":
        print("Thanks for playing! 👋")
        break
    else:
        print("Invalid choice. Please try again.\n")
