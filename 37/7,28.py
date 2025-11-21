def most_rolled(rolls):
    record = 1
    record_digit = rolls[0]
    current_rec = 1

    for i in range(1, len(rolls)):
        if rolls[i] == rolls[i - 1]:
            current_rec += 1
        else:
            if current_rec > record:
                record = current_rec
                record_digit = rolls[i - 1]
            current_rec = 1

    if current_rec > record:
        record_digit = rolls[-1]

    return int(record_digit)


print(most_rolled("123332"))
print(most_rolled("5233165554211"))
print(most_rolled("2133"))