def is_prime(number):
    if number < 2:
        return False
    for divisor in range(2, number):
        if number % divisor == 0:
            return False
    return True

def f(n):
    count_primes = 0
    current_number = 1
    while count_primes < n:
        current_number += 1
        if is_prime(current_number):
            count_primes += 1
    return current_number

n = int(input("Enter n: "))
print(f(n))