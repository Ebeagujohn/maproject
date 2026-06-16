try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    operator = input("Enter operator (+, -, *, /): ")

    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        result = num1 / num2
    else:
        result = "Invalid operator"

    print(result)


except ZeroDivisionError:
    print("Error: You cannot divide a number by zero.")

except ValueError:
    print("Error: Please enter valid whole numbers only.")

# exercise four
try:
    with open("marks.txt", "r") as file:
        print(file.read())
except FileNotFoundError:
    print("Error: The file 'marks.txt' was not found.")