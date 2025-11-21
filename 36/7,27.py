def f(product_code):
    if len(product_code) != 4 or not product_code.isdigit():
        return False
    
    sum_first_three = int(product_code[0]) + int(product_code[1]) + int(product_code[2])
    control_digit = sum_first_three % 7
    
    return control_digit == int(product_code[3])

code = input("Enter product code: ")
print(f(code))