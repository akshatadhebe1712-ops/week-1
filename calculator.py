import math


class Calculator:
    """Store two numbers and perform basic calculations with them."""

    def __init__(self, first_number, second_number=0):
        # Save the numbers so each method can use them.
        self.first_number = first_number
        self.second_number = second_number

    def add(self):
        return self.first_number + self.second_number

    def subtract(self):
        return self.first_number - self.second_number

    def multiply(self):
        return self.first_number * self.second_number

    def divide(self):
        # Division by zero is not allowed.
        if self.second_number == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return self.first_number / self.second_number

    def square_root(self):
        if self.first_number < 0:
            raise ValueError("Square root of a negative number is not supported.")
        return math.sqrt(self.first_number)

    def power(self):
        return self.first_number ** self.second_number

    def percentage(self):
        return (self.first_number / 100) * self.second_number


def calculator():
    """Run the interactive calculator menu."""
    while True:
        print("\n===== PYTHON CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Square Root")
        print("6. Power")
        print("7. Percentage")
        print("8. Exit")

        choice = input("\nEnter your choice (1-8): ")

        if choice == "8":
            print("Thank you for using Calculator!")
            break

        if choice == "5":
            number = float(input("Enter a number: "))
            calculation = Calculator(number)
            try:
                print("Square Root:", calculation.square_root())
            except ValueError as error:
                print(error)
            continue

        if choice in ["1", "2", "3", "4", "6", "7"]:
            first_number = float(input("Enter first number: "))
            second_number = float(input("Enter second number: "))
            calculation = Calculator(first_number, second_number)

            if choice == "1":
                result = calculation.add()
            elif choice == "2":
                result = calculation.subtract()
            elif choice == "3":
                result = calculation.multiply()
            elif choice == "4":
                try:
                    result = calculation.divide()
                except ZeroDivisionError as error:
                    print("Error!", error)
                    continue
            elif choice == "6":
                result = calculation.power()
            else:
                result = calculation.percentage()

            label = "Percentage" if choice == "7" else "Result"
            print(f"{label}: {result}")
        else:
            print("Invalid choice! Please select 1 to 8.")


# Run the menu only when this file is started directly.
if __name__ == "__main__":
    calculator()
