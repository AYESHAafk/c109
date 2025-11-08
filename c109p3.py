import turtle
wn=turtle.Screen()
wn.bgcolor("lavender")
wn.title("Tile")

pen=turtle.Turtle()
size=0
while True:
    for i in range (6):
        pen.fd(size)
        pen.left(60)
        size=size+5

 