"""
Simple Command Line Calculator
Supports +, -, *, / operations.
"""


def calculator():
    print("Simple Calculator")
    print("Operations: +, -, *, /")
    print("Type 'quit' to exit\n")

    while True:
        expression = input("Enter calculation (e.g. 5 + 3): ")

        if expression.lower() == 'quit':
            print("Goodbye!")
            break

        parts = expression.split()

        if len(parts) != 3:
            print("Invalid format. Use: number operator number\n")
            continue

        num1_str, operator, num2_str = parts

        try:
            num1 = float(num1_str)
            num2 = float(num2_str)
        except ValueError:
            print("Invalid numbers entered.\n")
            continue

        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            if num2 == 0:
                print("Error: Division by zero.\n")
                continue
            result = num1 / num2
        else:
            print("Invalid operator. Use +, -, *, or /\n")
            continue

        print(f"Result: {result}\n")


if __name__ == "__main__":
    calculator()
