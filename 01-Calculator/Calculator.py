def calculator():
    print("Welcome to the Console Calculator!")
    print("Enter numbers and operations like a real calculator.")
    print("Example: 5 + 3 * 2 =")
    print("Type 'clear' to start over, 'exit' to quit.")

    result = None
    operation = None

    while True:
        try:
            if result is None:
                user_input = input("Enter first number: ")
                if user_input.lower() == 'exit':
                    break
                elif user_input.lower() == 'clear':
                    print("Cleared.")
                    continue
                result = float(user_input)
            else:
                user_input = input(f"{result} ")
                if user_input.lower() == 'exit':
                    break
                elif user_input.lower() == 'clear':
                    result = None
                    operation = None
                    print("Cleared.")
                    continue

            while True:
                op_input = input("Enter operation (+, -, *, /, =): ")
                if op_input.lower() == 'exit':
                    return
                elif op_input.lower() == 'clear':
                    result = None
                    operation = None
                    print("Cleared.")
                    break
                elif op_input == '=':
                    print(f"Result: {result}")
                    break
                elif op_input in ['+', '-', '*', '/']:
                    operation = op_input
                    num_input = input("Enter number: ")
                    if num_input.lower() == 'exit':
                        return
                    elif num_input.lower() == 'clear':
                        result = None
                        operation = None
                        print("Cleared.")
                        break
                    num = float(num_input)
                    if operation == '+':
                        result += num
                    elif operation == '-':
                        result -= num
                    elif operation == '*':
                        result *= num
                    elif operation == '/':
                        if num == 0:
                            print("Error: Division by zero")
                            result = None
                            break
                        result /= num
                else:
                    print("Invalid operation. Use +, -, *, /, or =")

            if result is not None:
                again = input("Do another calculation? (y/n): ").lower()
                if again != 'y':
                    break
            result = None
            operation = None

        except ValueError:
            print("Invalid input. Please enter numbers only.")
            result = None
            operation = None

if __name__ == "__main__":
    calculator()
