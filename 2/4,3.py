import math

def triangle_formula(a,b,c):
    s = (a+b+c)/2

    area = math.sqrt(s*(s-a)*(s-b)*(s-c))

    print(f"The area of a triangle with sides {a} {b} {c} is {area}")

triangle_formula(3,4,5)