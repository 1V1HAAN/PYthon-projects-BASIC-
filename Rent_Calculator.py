# Rent Calculator
#This program calculates how much person are their and divide the rent equally to tell how much 
# each person has to pay.
#This program takes
#Total persons
#Total rent amount
#Total utility amount
#Total Food amount

def calculate_rent():
    Total_persons = int(input("Enter the total number of persons: "))
    Total_rent_amount = float(input("Enter the total rent amount in ₹: "))
    Total_utility_amount = float(input("Enter the total utility amount in ₹: "))
    Total_food_amount = float(input("Enter the total food amount in ₹: "))

    Total_amount = Total_rent_amount + Total_utility_amount + Total_food_amount
    Amount_per_person = Total_amount / Total_persons
    print(f"Each person has to pay: ₹{Amount_per_person}")



calculate_rent()
    


