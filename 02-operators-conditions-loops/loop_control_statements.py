# Loop Control Statements:
# 1. break
# 2. continue
# 3. pass

# # 1. Break: breaks the loop whenever specified
# for i in range(1, 11):
#     if i == 5:  # loop breaks when i reaches 5
#         break
#     print(i)

# # Print prime numbers in a range:
# lower = int(input("Enter the lower range: "))
# upper = int(input("Enter the upper range: "))
# for i in range(lower, upper + 1):
#     for j in range(2, i):
#         if i % j == 0:
#             break
#     else:
#         print(i)

# # 2. Continue: it skips the perticular/current iteration
# for i in range(1, 11):
#     if i == 5: # skips the iteration when i reaches 5 and does not print it
#         continue 
#     print(i)

# 3. Pass: passing something
for i in range(10, 0, -1):
    pass # can be used for leaving out one block of code for some time.