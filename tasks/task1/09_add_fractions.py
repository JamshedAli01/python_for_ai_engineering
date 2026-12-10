# Q9: Find the sum of two fractions using the numerator and denominator values
# provided by the user.
num1 = int(input("Enter the numerator of first fraction: "))
den1 = int(input("Enter the denominator of first fraction: "))
num2 = int(input("Enter the numerator of second fraction: "))
den2 = int(input("Enter the denominator of second fraction: "))

sum = (num1 / den1) + (num2 / den2)
print(f"The sum is: {sum: .3f}")
