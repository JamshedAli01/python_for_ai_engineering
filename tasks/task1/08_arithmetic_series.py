# Q8: Given the first two terms of an arithmetic series, find its Nth term.
# Assume all inputs are provided by the user.
first = int(input("Enter first term: "))
second = int(input("Enter second term: "))
n = int(input("Which term to be found: "))
nth = first + (n - 1) * (second - first)
print("The ", n, "th term is: ", nth, sep = "")
