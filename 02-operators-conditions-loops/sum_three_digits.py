num = int(input("Enter any 3 digit number: "))
sum = 0
sum += num % 10
num = num // 10
sum += num % 10
num = num // 10
sum += num % 10

print(sum)