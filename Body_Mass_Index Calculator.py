def BMI_Calc():
    print("This is a BMI Calculator.")
    name = input("Enter your name here:")
    age = int(input("Enter your age here:"))
    height = float(input("Enter your height in meters:"))
    weight = float(input("Enter you weight in kgs:"))
    h2 = height * height
    BMI = weight /  h2
    print("====Health Report====")
    print(f"Name = {name}")
    print(f"Age = {age}")
    print(f"Height = {height}")
    print(f"Weight = {weight}")
    print(f"BMI = {BMI}")
    print("=====================")



BMI_Calc()
