# Draw spiralling square using turtle
import turtle
turtle.Screen().bgcolor("fuchsia")
turtle.Screen().setup(300,400)
polygon = turtle.Turtle()

side_pol = 4
length_pol = 77
angle_pol = 360.0/side_pol
size = 5

for i in range (100):
    polygon.forward(size)
    polygon.right(angle_pol)
    size = size + 5

turtle.done()