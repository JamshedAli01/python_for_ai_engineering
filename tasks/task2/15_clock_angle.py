# Q.15: Note: There can be two angles between hands; we need to print a minimum of two.
# Also, we need to print the floor of the final result angle.
# For example, if the final angle is 10.61, we need to print 10.
hours = int(input("Enter the hours: "))
minutes = int(input("Enter the minutes: "))
hours = hours % 12
angle = abs(30 * hours - 5.5 * minutes)

print(int(min(angle, 360 - angle)))
