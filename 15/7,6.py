credit_num = "5290312400019022"

def hide(card_number):
    return card_number[:2] + "*" * (len(card_number) - 6) + card_number[-4:]

print(hide(credit_num))