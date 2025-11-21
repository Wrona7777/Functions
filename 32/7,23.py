def f(password):
    if len(password) < 6:
        return False
    return len(set(password)) == len(password) #set to zbiór unikalnych znaków

password = input("Enter password: ")
print(f(password))