# Menu driven program:

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
op = input("Enter the operation: ")

if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/": 
    if b == 0:
        print("Division with zero not possible.")
    else:
        print(a / b)
elif op == "%":
    if b == 0:
            print("Division with zero not possible.")
    else:
        print(a % b)
else:
    print("Invalid operator.")