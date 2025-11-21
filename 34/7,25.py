def f(x, y):
    total = 0
    for number in range(x, y + 1):
        if number % 6 == 0 and number % 4 != 0:
            total += number
    return total

x = int(input("Enter x: "))
y = int(input("Enter y: "))
print(f(x, y))