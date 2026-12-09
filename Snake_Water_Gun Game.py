import random


def snake_water_gun():
    options = ["snake", "water", "gun"]

    print("1. Snake")
    print("2. Water")
    print("3. Gun")

    choice = input("Enter your choice (1-3): ").strip()

    if choice == "1":
        user = "snake"
    elif choice == "2":
        user = "water"
    elif choice == "3":
        user = "gun"
    else:
        print("Invalid choice.")
        return

    computer = random.choice(options)
    print("Computer chose:", computer)

    if user == computer:
        print("It's a tie!")
    elif (
        (user == "snake" and computer == "water")
        or (user == "water" and computer == "gun")
        or (user == "gun" and computer == "snake")
    ):
        print("You win!")
    else:
        print("Computer wins!")


snake_water_gun()