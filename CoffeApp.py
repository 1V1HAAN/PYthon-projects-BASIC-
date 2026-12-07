git def Coffe_App():
    name= input("Enter your name here:")
    age= int(input("Enter your age here:"))
    address = input("Enter your address:")

    print("Hey! Welcome to Python Coffe App:")
    print("====MENU====")
    print("1. Cold Coffe = $1")
    print("2. Hot Coffe = $1")
    print("3. Latte = $3")
    print("4. Americano = $6.7")
    print("5. Cappucinno = $5")
    print("6. Exit")

    choice = int(input("Enter the serial no. for order:"))
    quantity = int(input("Enter the quantity of item"))

    if(choice == 1):
        cost = 1 * quantity
        print(f"Cold Coffe X{quantity} is ${cost}")

    elif(chpoice == 2):
        cost_2 = 1 * quantity
        print(f"Hot Coffe X{quantity} is ${cost_2}")    

        