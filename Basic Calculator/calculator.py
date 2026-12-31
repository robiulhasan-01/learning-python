number = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /, %, //, **): ")
number2 = float(input("Enter second number: "))

if operator == "+":
    print(number + number2) 
elif operator == "-":
    print(number - number2)
elif operator == "*":
    print(number * number2)
elif operator == "/":
    print(number / number2)
elif operator == "%":
    print(number % number2)
elif operator == "//":
    print(number // number2)
elif operator == "**":
    print(number ** number2)
else:
    print("Invalid operator")