# Q.7: Reverse a given integer number.
num = int(input("Enter a number: "))
sign = -1 if num < 0 else 1
num = abs(num)
reversed_num = 0

while num != 0:
    reversed_num = reversed_num * 10 + num % 10
    num //= 10

print("The reversed number:", sign * reversed_num)
