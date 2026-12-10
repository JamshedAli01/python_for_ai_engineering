# # pairs of numbers from 1 to 4
# # Code:
# for i in range(1, 5):
#     for j in range(1, 5):
#         print(i, j)

# # printing pattern questions:
# # Question:- print the given pattern until user says
# # * 
# # * * 
# # * * * 
# # * * * * 
# # * * * * *
# # Code:
# rows = int(input("Enter the number of rows: "))
# for i in range(1, rows + 1):
#     for j in range(1, i + 1):
#         print("* ", end = "")
#     print()

rows = int(input("Enter number of rows: "))
for i in range(1, rows + 1):
    for j in range (1, i + 1):
        print(j, end = "")
    for k in range(i - 1, 0, -1):
        print(k, end = "")
    print()