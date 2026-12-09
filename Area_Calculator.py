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


area_calculator()