# writing the code to print a table: using while loop

num = int(input("Enter the number: "))
i = 1
while i <= 10:
    print(num, "*", i, "=", num * i)
    i += 1

else:
    print("The table has been written.")

# else can be used with while