try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2

    print("Division =", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")
