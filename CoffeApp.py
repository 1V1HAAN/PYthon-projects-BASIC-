<<<<<<< HEAD
def Coffe_App():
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
    quantity = int(input("Enter the quantity of item:"))

    if(choice == 1):
        cost = 1 * quantity
        print(f"Cold Coffe X{quantity} is ${cost}")

    elif(choice == 2):
        cost_2 = 1 * quantity
        print(f"Hot Coffe X{quantity} is ${cost_2}")
    elif(choice == 3):
        cost_3 = 3 * quantity
        print(f"Hot Coffe X{quantity} is ${cost_3}")
    elif(choice == 4):
        cost_4 = 6.7 * quantity
        print(f"Hot Coffe X{quantity} is ${cost_4}")
    elif(choice == 5):
        cost_5 = 5 * quantity
        print(f"Hot Coffe X{quantity} is ${cost_5}")
    elif(choice == 6):
        
        print(f"Thanks for Using Python Coffe App")



Coffe_App()


        
=======



        
>>>>>>> 15655875c1aa5d7e0c415c89ea10013b6e708c34
