import random


def generate_password():
    length = int(input("Enter password length (3 to 10): "))

    if length < 3 or length > 10:
        print("Password length must be between 3 and 10.")
        return

    smallest = 10 ** (length - 1)
    greatest = (10 ** length) - 1
    password = random.randint(smallest, greatest)
    print("Generated password:", password)


generate_password()