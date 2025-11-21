import turtle

window = turtle.Screen()
window.bgcolor("lightgreen")

pen = turtle.Turtle()
pen.speed(5)

def draw_square(side_length):
    for i in range(4):
        pen.forward(side_length)
        pen.right(90)

def draw_rectangle(a,b):
    for i in range(4):
        if i % 2 == 0:
            pen.forward(a)
        else:
            pen.forward(b)
        pen.right(90)

def triangle(a):
    for i in range(3):
        pen.forward(a)
        pen.right(120)

draw_square(30)
pen.penup()
pen.goto(-100,100)

pen.pendown()
draw_rectangle(30,50)
pen.penup()
pen.goto(-200,100)

pen.pendown()
triangle(30)

pen.hideturtle()
window.mainloop()