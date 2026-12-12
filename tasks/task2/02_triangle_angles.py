# Q.2: Write a program that takes a user input of three angles and finds out whether they can form a triangle.
a = float(input("Enter the first angle (in degrees): "))
b = float(input("Enter the second angle (in degrees): "))
c = float(input("Enter the third angle (in degrees): "))

if a > 0 and b > 0 and c > 0 and a + b + c == 180:
    print("The given angles can form a triangle.")
else:
    print("The given angles cannot form a triangle.")
