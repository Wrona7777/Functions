def f(n1, n2, n3):
    return n1 < 0 or n2 < 0 or n3 < 0

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

print(f(a, b, c))