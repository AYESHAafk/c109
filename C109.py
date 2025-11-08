import turtle
turtle.Screen().bgcolor("orange")
turtle.Screen().setup(300,400)
polygon=turtle.Turtle()

sides=int(input('enter the number of sides'))
lengh=int(input("enter the lenth"))
angle=360/sides

for i in range(sides):
    polygon.forward(lengh)
    polygon.right(angle)

turtle.done()