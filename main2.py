# Draw 6-sided star using turtle
import turtle
turtle.Screen().bgcolor("fuchsia")
turtle.Screen().setup(300,400)
polygon = turtle.Turtle()

side_pol = 3
length_pol = 80
angle_pol = 360.0/side_pol

for i in range (side_pol):
    polygon.forward(length_pol)
    polygon.left(angle_pol)

polygon.penup()
polygon.left(90)
polygon.forward(length_pol/2)
polygon.right(90)
polygon.pendown()

for i in range (side_pol):
    polygon.forward(length_pol)
    polygon.right(angle_pol)

turtle.done()