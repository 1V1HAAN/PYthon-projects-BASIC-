









import random


def calculator():
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    choice = input("Enter choice (1-4): ").strip()

    if choice == "1":
        print("Result:", num1 + num2)
    elif choice == "2":
        print("Result:", num1 - num2)
    elif choice == "3":
        print("Result:", num1 * num2)
    elif choice == "4":
        if num2 == 0:
            print("Cannot divide by zero.")
        else:
            print("Result:", num1 / num2)
    else:
        print("Invalid choice.")


def convert_to_inr():
    print("1. US Dollar (USD)")
    print("2. Euro (EUR)")
    print("3. British Pound (GBP)")
    print("4. UAE Dirham (AED)")
    print("5. Japanese Yen (JPY)")

    choice = input("Choose currency (1-5): ").strip()
    amount = float(input("Enter amount: "))

    if amount < 0:
        print("Amount cannot be negative.")
        return

    if choice == "1":
        rate = 92.55
        print("INR:", round(amount * rate, 2))
    elif choice == "2":
        rate = 100.70
        print("INR:", round(amount * rate, 2))
    elif choice == "3":
        rate = 120.90
        print("INR:", round(amount * rate, 2))
    elif choice == "4":
        rate = 25.20
        print("INR:", round(amount * rate, 2))
    elif choice == "5":
        rate = 0.5738
        print("INR:", round(amount * rate, 2))
    else:
        print("Invalid choice.")


def check_temperature():
    temp = float(input("Enter temperature in Celsius: "))

    if temp < 10:
        print("It's very cold outside.")
    elif temp < 20:
        print("It's cold outside.")
    elif temp <= 30:
        print("The weather is pleasant.")
    elif temp <= 38:
        print("It's warm outside.")
    else:
        print("It's very hot outside.")


def area_calculator():
    pi = 3.14159

    while True:
        print("\n=== Area Calculator ===")
        print("1. Circle")
        print("2. Rectangle")
        print("3. Square")
        print("4. Triangle")
        print("5. Exit")

        choice = input("Enter serial number (1-5): ").strip()

        if choice == "1":
            radius = float(input("Enter radius: "))
            if radius >= 0:
                area = pi * radius * radius
                print(f"Area of circle: {area:.2f}")
            else:
                print("Radius cannot be negative.")
        elif choice == "2":
            length = float(input("Enter length: "))
            width = float(input("Enter width: "))
            if length >= 0 and width >= 0:
                area = length * width
                print(f"Area of rectangle: {area:.2f}")
            else:
                print("Length and width cannot be negative.")
        elif choice == "3":
            side = float(input("Enter side length: "))
            if side >= 0:
                area = side * side
                print(f"Area of square: {area:.2f}")
            else:
                print("Side length cannot be negative.")
        elif choice == "4":
            base = float(input("Enter base: "))
            height = float(input("Enter height: "))
            if base >= 0 and height >= 0:
                area = 0.5 * base * height
                print(f"Area of triangle: {area:.2f}")
            else:
                print("Base and height cannot be negative.")
        elif choice == "5":
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1, 2, 3, 4, or 5.")


def BMI_Calc():
    print("This is a BMI Calculator.")
    name = input("Enter your name here: ")
    age = int(input("Enter your age here: "))
    height = float(input("Enter your height in meters: "))
    weight = float(input("Enter your weight in kgs: "))

    if height <= 0:
        print("Height must be greater than zero.")
        return

    bmi = weight / (height * height)
    print("====Health Report====")
    print(f"Name = {name}")
    print(f"Age = {age}")
    print(f"Height = {height}")
    print(f"Weight = {weight}")
    print(f"BMI = {bmi:.2f}")
    print("=====================")


def TO_DO_LIST_MANAGER():
    tasks = []
    done = []

    while True:
        print("\n1. Add task\n2. Delete task\n3. Complete task\n4. View tasks\n5. Exit")
        choice = input("Enter serial number: ").strip()

        if choice == "1":
            task = input("Enter task: ").strip()
            if task:
                tasks.append(task)
                done.append(False)
                print("Added:", task)
            else:
                print("Task cannot be empty.")
        elif choice in ("2", "3"):
            if not tasks:
                print("No tasks available.")
                continue

            for index, task in enumerate(tasks, 1):
                status = "Done" if done[index - 1] else "Pending"
                print(f"{index}. {task} [{status}]")

            number = int(input("Enter serial number: "))
            if number < 1 or number > len(tasks):
                print("Invalid serial number.")
            elif choice == "2":
                removed = tasks.pop(number - 1)
                done.pop(number - 1)
                print("Deleted:", removed)
            else:
                done[number - 1] = True
                print("Completed:", tasks[number - 1])
        elif choice == "4":
            if not tasks:
                print("No tasks available.")
            else:
                for index, task in enumerate(tasks, 1):
                    status = "Done" if done[index - 1] else "Pending"
                    print(f"{index}. {task} [{status}]")
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Invalid choice.")


def Coffe_App():
    name = input("Enter your name here: ")
    age = int(input("Enter your age here: "))
    address = input("Enter your address: ")

    print("\nHey! Welcome to Python Coffe App:")
    print("====MENU====")
    print("1. Cold Coffe = $1")
    print("2. Hot Coffe = $1")
    print("3. Latte = $3")
    print("4. Americano = $6.7")
    print("5. Cappucinno = $5")
    print("6. Exit")

    choice = int(input("Enter the serial no. for order: "))
    if choice == 6:
        print("Thanks for Using Python Coffe App")
        return

    quantity = int(input("Enter the quantity of item: "))

    if choice == 1:
        cost = 1 * quantity
        print(f"Cold Coffe X{quantity} is ${cost}")
    elif choice == 2:
        cost_2 = 1 * quantity
        print(f"Hot Coffe X{quantity} is ${cost_2}")
    elif choice == 3:
        cost_3 = 3 * quantity
        print(f"Latte X{quantity} is ${cost_3}")
    elif choice == 4:
        cost_4 = 6.7 * quantity
        print(f"Americano X{quantity} is ${cost_4}")
    elif choice == 5:
        cost_5 = 5 * quantity
        print(f"Cappucinno X{quantity} is ${cost_5}")
    else:
        print("Invalid choice.")


def rock_paper_scissors():
    options = ["rock", "paper", "scissors"]
    print("1. Rock\n2. Paper\n3. Scissors")
    choice = input("Enter your choice (1-3): ").strip()

    user = {"1": "rock", "2": "paper", "3": "scissors"}.get(choice)
    if user is None:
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


def snake_water_gun():
    options = ["snake", "water", "gun"]
    print("1. Snake\n2. Water\n3. Gun")
    choice = input("Enter your choice (1-3): ").strip()

    user = {"1": "snake", "2": "water", "3": "gun"}.get(choice)
    if user is None:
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


def generate_password():
    length = int(input("Enter password length (3 to 10): "))

    if length < 3 or length > 10:
        print("Password length must be between 3 and 10.")
        return

    smallest = 10 ** (length - 1)
    greatest = (10 ** length) - 1
    print("Generated password:", random.randint(smallest, greatest))


def Control_Panel():
    print("Welcome to the Control Panel!")
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    email = input("Enter your email: ")
    print("Signed up in the control panel successfully.")

    while True:
        print("\n====Control Panel====")
        print("1. Calculator")
        print("2. Currency Converter")
        print("3. Temperature Checker")
        print("4. Area Calculator")
        print("5. BMI Calculator")
        print("6. To-Do List Manager")
        print("7. Coffee App")
        print("8. Rock Paper Scissors Game")
        print("9. Snake Water Gun Game")
        print("10. Password Generator")
        print("11. Exit")
        print("======================")

        choice = input("Enter your choice (1-11): ").strip()

        if choice == "1":
            calculator()
        elif choice == "2":
            convert_to_inr()
        elif choice == "3":
            check_temperature()
        elif choice == "4":
            area_calculator()
        elif choice == "5":
            BMI_Calc()
        elif choice == "6":
            TO_DO_LIST_MANAGER()
        elif choice == "7":
            Coffe_App()
        elif choice == "8":
            rock_paper_scissors()
        elif choice == "9":
            snake_water_gun()
        elif choice == "10":
            generate_password()
        elif choice == "11":
            print("Exiting Control Panel. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 11.")


Control_Panel()