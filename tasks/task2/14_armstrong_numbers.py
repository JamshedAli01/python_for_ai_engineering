# Q.14: Print all the Armstrong numbers in a given range.
# Armstrong number is a number that is equal to the sum of cubes of its digits.
# For example 0, 1, 153, 370, 371 and 407 are the Armstrong numbers.
lower = int(input("Enter the lower limit: "))
upper = int(input("Enter the upper limit: "))
numbers = []

for i in range(lower, upper + 1):
    num = i
    total = 0
    if num < 0:
        continue
    while num > 0:
        digit = num % 10
        total += digit ** 3
        num //= 10
    if i == total:
        numbers.append(str(i))

print(" ".join(numbers))
