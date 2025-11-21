def min_coins_for_amount(amount_to_pay):
    if amount_to_pay <= 0:
        return 0
    coins_5 = amount_to_pay // 5
    remainder_after_5 = amount_to_pay % 5
    coins_2 = remainder_after_5 // 2
    remainder_after_2 = remainder_after_5 % 2
    coins_1 = remainder_after_2
    return coins_5 + coins_2 + coins_1

amount = int(input("Enter amount to pay: "))
print(min_coins_for_amount(amount))