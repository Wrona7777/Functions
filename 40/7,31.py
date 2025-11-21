def power(number, _power):
    if _power == 1:
        return number

    return number * power(number,_power-1)

print(power(5,3))