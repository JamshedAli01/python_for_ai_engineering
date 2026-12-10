# Q4: Find the Euclidean distance between two coordinates entered by the user.
import math # imported math for using it's sqrt function and pi

x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
print("(x1, y1) = (", x1, ", ", y1, ")", sep = "")

x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))
print("(x2, y2) = (", x2, ", ", y2, ")", sep = "")

distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
print(f"The distance from P1 to P2 is: {distance: .3f}") # rounds off to 3 digits after point
