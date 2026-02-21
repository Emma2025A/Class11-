# Draw polygon using turtle
import turtle
turtle.Screen().bgcolor("fuchsia")
turtle.Screen().setup(300,400)
polygon = turtle.Turtle()

side_pol = 7
length_pol = 77
angle_pol = 360.0/side_pol

for i in range (side_pol):
    polygon.forward(length_pol)
    polygon.right(angle_pol)

turtle.done()