
def calculator():
    print("\n--- Arithmetic Calculator ---")
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Result:", a + b)
    elif choice == "2":
        print("Result:", a - b)
    elif choice == "3":
        print("Result:", a * b)
    elif choice == "4":
        if b != 0:
            print("Result:", a / b)
        else:
            print("Cannot divide by zero")
    else:
        print("Invalid choice")


def currency_converter():
    print("\n--- Currency Converter ---")
    amount = float(input("Enter amount in INR: "))

    print("1. INR to USD")
    print("2. INR to EUR")
    choice = input("Enter choice: ")

    if choice == "1":
        print("USD:", amount / 90)
    elif choice == "2":
        print("EUR:", amount / 105)
    else:
        print("Invalid choice")

    print("Note: Sample exchange rates are used.")


def unit_converter():
    print("\n--- Unit Converter ---")
    print("1. Kilometers to Meters")
    print("2. Meters to Kilometers")
    print("3. Kilograms to Grams")
    print("4. Celsius to Fahrenheit")

    choice = input("Enter choice: ")
    value = float(input("Enter value: "))

    if choice == "1":
        print("Meters:", value * 1000)
    elif choice == "2":
        print("Kilometers:", value / 1000)
    elif choice == "3":
        print("Grams:", value * 1000)
    elif choice == "4":
        print("Fahrenheit:", (value * 9/5) + 32)
    else:
        print("Invalid choice")


while True:
    print("\n===== INTERACTIVE CALCULATOR & UNIT CONVERTER =====")
    print("1. Arithmetic Calculator")
    print("2. Currency Converter")
    print("3. Unit Converter")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        calculator()
    elif choice == "2":
        currency_converter()
    elif choice == "3":
        unit_converter()
    elif choice == "4":
        print("Thank you for using the program!")
        break
    else:
        print("Invalid choice. Try again.")
