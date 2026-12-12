# Q.9: Write a program that keeps on accepting a number from the user until the user enters Zero.
# Display the sum and average of all the numbers.
n = int(input("Enter a number (0 for exit): "))
total = 0
counter = 0

while n != 0:
    total += n
    counter += 1
    n = int(input("Enter the number (0 for exit): "))

print("Sum:", total)
average = total / counter if counter else 0
print(f"Avg = {average:.3f}")
