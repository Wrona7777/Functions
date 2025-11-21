def calculate(n):
    if n == 1:
        return n
    return n + calculate(n-1)

print(calculate(10))