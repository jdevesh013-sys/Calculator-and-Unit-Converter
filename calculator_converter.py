def get_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def arithmetic():
    print("\n--- Arithmetic ---")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    while True:
        choice = input("Choose an operation (1-4): ").strip()
        if choice in ("1", "2", "3", "4"):
            break
        print("Invalid choice. Please select 1, 2, 3, or 4.")

    num1 = get_number("Enter the first number: ")
    num2 = get_number("Enter the second number: ")

    if choice == "1":
        result = num1 + num2
        symbol = "+"
    elif choice == "2":
        result = num1 - num2
        symbol = "-"
    elif choice == "3":
        result = num1 * num2
        symbol = "*"
    else:
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
            return
        result = num1 / num2
        symbol = "/"

    print(f"Result: {num1} {symbol} {num2} = {result}")


def km_to_miles():
    print("\n--- Kilometres to Miles ---")
    km = get_number("Enter distance in kilometres: ")
    if km < 0:
        print("Distance cannot be negative.")
        return
    miles = km * 0.621371
    print(f"{km} km = {miles:.4f} miles")


def celsius_to_fahrenheit():
    print("\n--- Celsius to Fahrenheit ---")
    celsius = get_number("Enter temperature in Celsius: ")
    fahrenheit = (celsius * 9 / 5) + 32
    print(f"{celsius}°C = {fahrenheit:.2f}°F")


def main():
    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Arithmetic Calculator")
        print("2. Kilometres to Miles")
        print("3. Celsius to Fahrenheit")
        print("4. Quit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            arithmetic()
        elif choice == "2":
            km_to_miles()
        elif choice == "3":
            celsius_to_fahrenheit()
        elif choice == "4":
            print("Thank you for using the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main()
