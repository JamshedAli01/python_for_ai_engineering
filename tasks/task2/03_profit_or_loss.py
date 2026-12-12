# Q.3: Write a program that takes a user input of cost price and selling price and determines whether it is a loss or a profit.
cost_price = float(input("Enter the cost of the product: "))
selling_price = float(input("Enter the selling price of the product: "))

if cost_price > selling_price:
    print("That is loss.")
elif cost_price == selling_price:
    print("That is neither loss nor profit.")
else:
    print("That is a profit.")
