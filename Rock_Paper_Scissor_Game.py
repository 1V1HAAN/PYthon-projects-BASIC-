import random


def rock_paper_scissors():
    options = ["rock", "paper", "scissors"]

    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    choice = input("Enter your choice (1-3): ").strip()

    if choice == "1":
        user = "rock"
    elif choice == "2":
        user = "paper"
    elif choice == "3":
        user = "scissors"
    else:
        print("Invalid choice.")
        return

    computer = random.choice(options)
    print("Computer chose:", computer)

    if user == computer:
        print("It's a tie!")
    elif (
        (user == "rock" and computer == "scissors")
        or (user == "paper" and computer == "rock")
        or (user == "scissors" and computer == "paper")
    ):
        print("You win!")
    else:
        print("Computer wins!")


rock_paper_scissors()