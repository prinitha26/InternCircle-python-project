# Project 01: Interactive Calculator & Unit Converter

# Conversion factors
CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


# Function to read valid numbers
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a number.")


# Arithmetic operations
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# Unit conversion functions
def km_to_miles(km):
    return km * CONVERSION_FACTORS["km_to_miles"]


def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32


def kg_to_pounds(kg):
    return kg * CONVERSION_FACTORS["kg_to_pounds"]


# Unit converter menu
def unit_converter():

    while True:

        print("\n----- UNIT CONVERTER -----")
        print("1. Kilometres to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Kilograms to Pounds")
        print("4. Back to Main Menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            km = read_number("Enter kilometres: ")
            print("Miles:", km_to_miles(km))

        elif choice == "2":
            c = read_number("Enter Celsius: ")
            print("Fahrenheit:", celsius_to_fahrenheit(c))

        elif choice == "3":
            kg = read_number("Enter kilograms: ")
            print("Pounds:", kg_to_pounds(kg))

        elif choice == "4":
            break

        else:
            print("Invalid choice! Select 1 to 4.")


# Main calculator menu
def main():

    while True:

        print("\n================================")
        print("   INTERACTIVE CALCULATOR")
        print("================================")

        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit Converter")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "6":
            print("Thank you for using Calculator!")
            break

        elif choice in ("1", "2", "3", "4"):

            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if choice == "1":
                result = add(a, b)

            elif choice == "2":
                result = subtract(a, b)

            elif choice == "3":
                result = multiply(a, b)

            else:
                result = divide(a, b)

            print("Result:", result)

        elif choice == "5":
            unit_converter()

        else:
            print("Invalid choice! Please select 1 to 6.")


# Program execution
if __name__ == "__main__":
    main()