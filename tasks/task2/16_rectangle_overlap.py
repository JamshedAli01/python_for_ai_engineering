# Q.16: Given two rectangles, find if the given two rectangles overlap or not.
# A rectangle is denoted by providing the x and y coordinates of two points: 
# the left top corner and the right bottom corner of the rectangle. Two rectangles sharing a side are considered overlapping.
# (L1 and R1 are the extreme points of the first rectangle and L2 and R2 are the extreme points of the second rectangle).
l1_x, l1_y = map(int, input("Enter L1 (x y): ").split())
r1_x, r1_y = map(int, input("Enter R1 (x y): ").split())
l2_x, l2_y = map(int, input("Enter L2 (x y): ").split())
r2_x, r2_y = map(int, input("Enter R2 (x y): ").split())

if r1_x < l2_x or r2_x < l1_x or r1_y > l2_y or r2_y > l1_y:
    print("Rectangles do not overlap")
else:
    print("Rectangles overlap")
