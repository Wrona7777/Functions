def f(palindrome):
    return palindrome == palindrome[::-1]

text = input("Enter text: ")
print(f(text))