# Q.13: Write a program to print whether a given number is a prime number or not.
n = int(input("Enter a number: "))

if n <= 1:
    print(n, "is not a prime.")
else:
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            print(n, "is not a prime.")
            break
    else:
        print(n, "is a prime number.")
