import turtle

# Set up the screen
window = turtle.Screen()
window.bgcolor("lightgreen")

pen = turtle.Turtle()
pen.speed(5)

def draw_square(side_length):
    for i in range(4):
        pen.forward(side_length)
        pen.right(90)

draw_square(100)

pen.hideturtle()
window.mainloop()