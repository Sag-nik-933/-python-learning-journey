def calculator():
    print("Select operation: +, -, *, /")
    
    try:
        num1 = float(input("Enter first number: "))
        operator = input("Enter operator (+, -, *, /): ").strip()
        num2 = float(input("Enter second number: "))

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            result = num1 / num2
        else:
            print("Error: Invalid operator! Please choose +, -, *, or /.")
            return

    except ValueError:
        print("Error: Invalid input! Please enter numeric values only.")
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    else:
        print(f"Result: {num1} {operator} {num2} = {result}")
    finally:
        print("Calculator session ended.")

calculator()
