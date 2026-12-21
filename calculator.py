operator = (input("Enter an operator: "))
num1 = int(input("Enter a number1: "))
num2 = int(input("Enter a number2: "))

if operator == "+":
    print(num1 + num2)

elif operator == "-":
    print(num1 - num2)

elif operator == "*":
    print(num1 * num2)

elif operator == "/":
    print(num1 / num2)

else :
    print("Wrong input or operator")

