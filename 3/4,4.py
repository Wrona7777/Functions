def sum_digits(number):
    number = str(abs(number))
    return number

num = int(input("numer podaj: "))
resoult = sum_digits(num)

print(f"Sum of digits in {resoult} is {len(resoult)}")