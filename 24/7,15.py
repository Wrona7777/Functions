def f(detector):
    people_in_room = 0
    i = 0
    while i < len(detector):
        if detector[i] == "+":
            people_in_room += 1
            i += 1
        elif detector[i] == "-":
            if i + 1 < len(detector) and detector[i + 1] == "-":
                people_in_room -= 1
                i += 2
            else:
                i += 1
        if people_in_room >= 3:
            return True
    return False

sequence = input("Enter detector sequence (+ and -): ")
print(f(sequence))