# Q.5: Display Fibonacci series up to 10 terms.
a = 0
b = 1
print("First 10 terms of Fibonacci series: ", end="")

for i in range(10):
    print(a, end=" ")
    a, b = b, a + b
