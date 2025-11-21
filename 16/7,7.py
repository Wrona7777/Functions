def is_binary(binary_number):
    for ch in binary_number:
        if ch not in ("0", "1"):
            return False
    return True

number = input("Enter a string of digits: ")
print(is_binary(number))