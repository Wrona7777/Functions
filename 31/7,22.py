def f(name):
    acronym = ""
    for word in name.split():
        acronym += word[0]
    return acronym

text = input("Enter text: ")
print(f(text))