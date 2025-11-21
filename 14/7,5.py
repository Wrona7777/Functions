num = int(input("Podaj numer: "))

def in_range(x :int, y :int) -> bool:
    if num >= x and num <= y:
        return True
    return False

print(f"numer {num} in range: {in_range(3,10)}")