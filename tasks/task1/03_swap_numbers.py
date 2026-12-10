# Q3: Take two numbers as input from the user and swap them without using
# any special Python syntax.
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

print("Before swap: a:", a," b:", b)

a = a + b  # a = 3 + 4 = 7
b = a - b  # b = 7 - 4 = 3
a = a - b  # a = 7 - 3 = 4
print("After swap: a:", a," b:", b)
