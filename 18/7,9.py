def f(number, even):
    total = 0
    for digit_char in str(number):
        digit = int(digit_char)
        if even == "y" and digit % 2 == 0:
            total += digit
        if even == "n" and digit % 2 == 1:
            total += digit
    return total

number = int(input("Enter number: "))
even_flag = input("Sum even digits? (y/n): ")
print(f(number, even_flag))