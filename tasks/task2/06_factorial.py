# Q.6: Find the factorial of a given number.
n = int(input("Enter a number: "))
factorial = 1

for i in range(1, n + 1):
    factorial *= i

print(n, "! = ", factorial, sep="")
