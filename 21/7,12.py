def f(n):
    asterisks = ""
    for i in range(n):
        asterisks += "*/"
    return asterisks[:-1]

n = int(input("Enter n: "))
print(f(n))