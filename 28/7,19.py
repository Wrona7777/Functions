def f(number):
    number_text = str(number)
    total = 0

    for digit_char in number_text:
        if number_text.count(digit_char) > 1:
            total += int(digit_char)
            
    return total

number = int(input("Enter number: "))
print(f(number))