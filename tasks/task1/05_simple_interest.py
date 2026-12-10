# Q5: Find the simple interest using the principal, interest rate, and time
# period provided by the user.
p = float(input("Principle amount: "))
r = float(input("The interest rate in % : "))
t = float(input("Time (years): "))

# I = prt
I = p * (r/100) * t
print("The simple interest:", I)
