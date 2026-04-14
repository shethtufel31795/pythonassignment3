# Write a Python program to handle exceptions in a simple calculator (division by zero, invalid input)

try:
    num1 = float(input("enter first number:"))
    num2 = float(input("enter second number:"))
    op = input("enter operator(+, -, *, /):")

    if op == "+":
        result = num1 + num2
    elif op =="-":
        result = num1 - num2
    elif op =="*":
        result = num1 * num2
    elif op == "/":
        result = num1 / num2
    else:
        print("invalid operator")
        result = None

        if result is not None:
            print(f"result:{result}")

# Handling division by zero

except ZeroDivisionError:
    print("error:cannot divide by zero")

#handling invalid input( like text instead of number)
except ValueError:
    print("error:please enter valid numbers!!")