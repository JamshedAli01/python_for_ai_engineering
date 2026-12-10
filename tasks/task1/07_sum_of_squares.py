# Q7: Find the sum of squares of the first n natural numbers, where n is
# provided by the user.
n = int(input("Enter the number of natural numbers: "))

total = (n * (n + 1) * (2 * n + 1)) // 6
print("Sum of squares till", n, "is", total)
