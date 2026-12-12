# Q.11: Write a program, which will find all such numbers between 1000 and 3000 (both included)
# such that each digit of the number is an even number.
# The numbers obtained should be printed in a space-separated sequence on a single line.
lower = 1000
upper = 3000
numbers = []

for i in range(lower, upper + 1):
    if all(int(digit) % 2 == 0 for digit in str(i)):
        numbers.append(str(i))

print(" ".join(numbers))
