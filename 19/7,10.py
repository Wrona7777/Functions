def f(x, y):
    count_negative_even = 0
    for number in range(x, y + 1):
        if number < 0 and number % 2 == 0:
            count_negative_even += 1
    return count_negative_even

x = int(input("Enter x: "))
y = int(input("Enter y: "))
print(f(x, y))