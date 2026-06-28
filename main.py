# ================================================
# ACTIVITY - COLORFUL FLOWER

# PART 1 - IMPORT AND SCREEN SETUP
import turtle

screen = turtle.Screen()
screen.bgcolor("lightblue")
screen.title("Colorful Flower")

# PART 2 - CREATE THE TURTLE
pen = turtle.Turtle()
pen.speed("fastest")
pen.width(2)

# PART 3 - DRAW FLOWER PETALS
colors = ["red", "yellow", "pink", "orange", "purple", "blue"]

for i in range(36):
    pen.color(colors[i % len(colors)])
    pen.begin_fill()

    for j in range(2):
        pen.circle(80, 60)
        pen.left(120)

    pen.end_fill()
    pen.right(10)

# PART 4 - DRAW FLOWER CENTER
pen.penup()
pen.goto(0, -20)
pen.pendown()

pen.color("gold", "yellow")
pen.begin_fill()
pen.circle(20)
pen.end_fill()

# PART 5 - DRAW STEM
pen.penup()
pen.goto(0, -20)
pen.setheading(270)
pen.pendown()

pen.color("green")
pen.width(5)
pen.forward(150)

# KEEP WINDOW OPEN
turtle.done()