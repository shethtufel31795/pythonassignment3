# Write a Python program to demonstrate handling multiple exceptions

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2

    print(f"Result: {result}")

    print()

# Handling division by zero
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

# Handling invalid input (non-integer values)
except ValueError:
    print("Error: Please enter valid integers!")

# Handling any other unexpected error
except Exception as e:
    print("An unexpected error occurred:", e)

finally:
    print("Program executed!")