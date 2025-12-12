import turtle 
turtle.Screen().bgcolor("orange")
turtle.Screen().setup(300,400)
poly=turtle.Turtle()
numside=6
sidelenth=70
angle=360/numside

for i in range (numside):
    poly.forward(sidelenth)
    poly.right(angle)


turtle.done()
