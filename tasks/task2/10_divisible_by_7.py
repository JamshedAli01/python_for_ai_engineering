# Q.10: Write a program which will find all such numbers which are divisible by 7 but
# are not a multiple of 5, between 2000 and 3200 (both included).
# The numbers obtained should be printed in a comma-separated sequence on a single line.
lower = 2000
upper = 3200
numbers = [str(i) for i in range(lower, upper + 1) if i % 7 == 0 and i % 5 != 0]
print(", ".join(numbers))
