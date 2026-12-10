# Q6: Given the total number of heads and legs, determine the number of dogs
# and chickens. For example, 4 heads and 12 legs gives 2 dogs and 2 chickens.
heads = int(input("Heads: "))
legs = int(input("Legs: "))

if legs % 2 != 0 or legs < 2 * heads or legs > 4 * heads:
    print("Invalid input! No valid combination of dogs and chickens.")
else:
    dogs = (legs - 2 * heads) // 2
    chicken = heads - dogs
    print("Dogs:", dogs)
    print("Chicken:", chicken)
