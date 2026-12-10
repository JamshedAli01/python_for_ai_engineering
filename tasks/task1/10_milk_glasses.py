# Q10: Given the dimensions of a milk tank and a cylindrical glass, find how
# many glasses of milk can be filled. Assume:
# Tank: height = 20 cm, length = 20 cm, breadth = 20 cm
# Glass: height = 3 cm, radius = 1 cm
import math # imported math for using it's sqrt function and pi

h1 = 20
l1 = 20
b1 = 20
h2 = 3
r2 = 1

volume_of_tank = h1 * l1* b1
volume_of_glass = math.pi * (r2 ** 2) * h2
glasses_per_tank = volume_of_tank / volume_of_glass
print(f"{glasses_per_tank:.3f}")
