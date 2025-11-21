def f(number1, number2, operator):
    if operator == "+":
        return number1 + number2
    elif operator == "-":
        return number1 - number2
    elif operator == "*":
        return number1 * number2
    elif operator == "%":
        return number1 % number2
    elif operator == "**":
        return number1 ** number2
    else:
        return None

first_number = int(input("Enter first number: "))
second_number = int(input("Enter second number: "))
operator_symbol = input("Enter operator (+,-,*,%,**): ")

print(f(first_number, second_number, operator_symbol))