def f(expression):
    result = int(expression[0])
    index = 1

    while index < len(expression):
        operator = expression[index]
        number = int(expression[index + 1])

        if operator == "+":
            result += number
        else:
            result -= number
            
        index += 2

    return result

expr = input("Enter expression: ")
print(f(expr))