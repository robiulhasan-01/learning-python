# # Create a basic calculator that can perform addition, subtraction, multiplication, division, modulus, floor division, and exponentiation.

# a = 50
# b = 3

# print("The Value of a + b is:", a + b)
# print("The Value of a - b is:", a - b)
# print("The Value of a * b is:", a * b) 
# print("The Value of a / b is:", a / b)



number1 = float(input("Enter The First Number: "))
operator = input("Enter The Operator: ")
number2 = float(input("Enter The Second Number: "))

operration = {
    "+" : number1 + number2,
    "-" : number1 - number2,
    "*" : number1 * number2,
    "/" : number1 / number2,
}

print(number1, operration[operator], number2)

print("Your Answer Is: ", operration[operator])