# Q.12: A robot moves in a plane starting from the original point (0,0).
# The robot can move toward UP, DOWN, LEFT and RIGHT with a given steps.
# UP 5
# DOWN 3
# LEFT 3
# RIGHT 2
# !
# Please write a program to compute the distance from current position after a sequence of movement and original point.
# If the distance is a float, then just print the nearest integer.
import math

x = 0
y = 0
step = input("Enter a direction (UP, DOWN, RIGHT, LEFT; \"!\" to exit): ")

while step != "!":
    direction = step.strip().upper()
    if direction == "UP":
        y += 1
    elif direction == "DOWN":
        y -= 1
    elif direction == "RIGHT":
        x += 1
    elif direction == "LEFT":
        x -= 1
    else:
        print("Enter a valid direction.")
    step = input("Enter a direction (UP, DOWN, RIGHT, LEFT; \"!\" to exit): ")

distance = math.sqrt(x ** 2 + y ** 2)
print("Distance covered:", round(distance))
