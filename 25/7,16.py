def f(n):
    if n == 1:
        return 0
    if n == 2:
        return 1
    
    previous = 0
    current = 1

    for step in range(3, n + 1):
        next_value = previous + current
        previous = current
        current = next_value

    return current

n = int(input("Enter n: "))
print(f(n))