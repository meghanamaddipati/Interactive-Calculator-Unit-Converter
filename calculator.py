
CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462,
    "usd_to_inr": 85.0
}



def read_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            return number

        except ValueError:
            print("Invalid input! Please enter a valid number.")




def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero!"
    return a / b

def km_to_miles(km):
    return km * CONVERSION_FACTORS["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def kg_to_pounds(kg):
    return kg * CONVERSION_FACTORS["kg_to_pounds"]


def currency_converter():
    print("\n--- Currency Converter ---")
    print("1. INR to USD")
    print("2. USD to INR")

    while True:
        choice = input("Choose conversion (1/2): ").strip()

        if choice == "1":
            amount = read_number("Enter amount in INR: ")
            result = amount / CONVERSION_FACTORS["usd_to_inr"]
            print(f"USD Amount: ${result:.2f}")
            break

        elif choice == "2":
            amount = read_number("Enter amount in USD: ")
            result = amount * CONVERSION_FACTORS["usd_to_inr"]
            print(f"INR Amount: Rs. {result:.2f}")
            break

        else:
            print("Invalid choice! Enter 1 or 2.")




def main():

    while True:

        print("\n================================")
        print("  INTERACTIVE CALCULATOR")
        print("================================")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Kilometer to Miles")
        print("6. Celsius to Fahrenheit")
        print("7. Kilograms to Pounds")
        print("8. Currency Converter")
        print("9. Exit")

        choice = input("\nEnter your choice (1-9): ").strip()

    

        if choice in ("1", "2", "3", "4"):

            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if choice == "1":
                print("Result:", add(a, b))

            elif choice == "2":
                print("Result:", subtract(a, b))

            elif choice == "3":
                print("Result:", multiply(a, b))

            elif choice == "4":
                print("Result:", divide(a, b))

    

        elif choice == "5":
            km = read_number("Enter distance in kilometers: ")
            print(f"Miles: {km_to_miles(km):.2f}")

        elif choice == "6":
            celsius = read_number("Enter temperature in Celsius: ")
            print(
                f"Fahrenheit: {celsius_to_fahrenheit(celsius):.2f} F"
            )

        elif choice == "7":
            kg = read_number("Enter weight in kilograms: ")
            print(f"Pounds: {kg_to_pounds(kg):.2f}")
        

        elif choice == "8":
            currency_converter()

        

        elif choice == "9":
            print("\nThank you for using the calculator!")
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please select between 1 and 9.")



if __name__ == "__main__":
    main()