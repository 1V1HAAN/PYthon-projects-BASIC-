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


check_temperature()