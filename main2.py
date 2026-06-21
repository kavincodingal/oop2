import turtle
class Face:
    def __init__(self):
        self.pen=turtle.Turtle()
        self.pen.speed(5)
    def drawcircle(self,x,y,r,c):
        self.pen.penup()
        self.pen.goto(x,y)
        self.pen.pendown()
        self.pen.fillcolor(c)

        self.pen.begin_fill()

        self.pen.circle(r)

        self.pen.end_fill()
    def draw_face(self):


self.drawcircle(0, -100, 100, "yellow")

# Left eye

self.drawcircle(-40, 20, 15, "white")

self.drawcircle(-40, 25, 7, "black")

# Right eye

self.drawcircle(40, 20, 15, "white")

self.drawcircle(40, 25, 7, "black")

# Smile

self.pen.penup()

self.pen.goto(-50, -20)

self.pen.pendown()

self.pen.setheading(-60)

self.pen.circle(60, 120)

# Create and draw face

screen = turtle.Screen()

screen.bgcolor("light blue")

my_face = Face()

my_face.draw_face()

turtle.done()