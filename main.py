import turtle
from turtle import Turtle, Screen
from random import choice
rgb_colors = []

"""
# Renkleri buradan bulup ekledik
import cologram
colors = colorgram.extract('dots.jpg', 80)
for color in colors:
    r = color.rgb.r
    g = color.rgb.g
    b = color.rgb.b

    rgb_colors.append((r,g,b))
"""
rgb_colors = [(208, 160, 82), (54, 89, 131), (146, 91, 40), (140, 26, 48), (222, 206, 108), (132, 177, 203), (158, 45, 83), (47, 55, 103), (167, 160, 38), (128, 189, 143), (84, 20, 44), (36, 42, 70), (187, 93, 105), (187, 139, 170), (84, 123, 181), (59, 39, 31), (78, 153, 165), (88, 157, 91), (195, 79, 72), (45, 74, 78), (161, 202, 220), (80, 73, 44), (57, 131, 121), (218, 176, 188), (220, 183, 166), (166, 207, 165), (179, 188, 211), (149, 37, 35), (46, 73, 71), (45, 65, 62)]

tim = Turtle()
turtle.colormode(255)
tim.speed(0)
tim.hideturtle()
tim.teleport(-315, -315)
for i in range(10):
    for j in range(10):
        tim.dot(20,choice(rgb_colors) )
        position = tim.pos()
        tim.teleport(position[0] + 70, position[1])
    position = tim.pos()
    tim.teleport(-315, position[1] + 70)

screen = Screen()
screen.exitonclick()