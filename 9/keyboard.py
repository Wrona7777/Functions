def input_string(message):
    s = input(message)
    return s

def input_integer(message):
    n = int(input(message))
    return n

def input_real(message):
    x = float(input(message))
    return x

def input_boolean(message):
    answer = input(message)
    return answer.lower() == 'y'