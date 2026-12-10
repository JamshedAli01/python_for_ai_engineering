
# Sequence: 1/1! + 2/2! + 3/3! + ... + n
n = int(input("Enter the number of terms: "))
sum = 0
fact = 1
for i in range(1, n + 1):
    fact = fact * i
    sum += i/fact
print(sum)