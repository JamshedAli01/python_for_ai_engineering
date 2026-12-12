# Q.4: Write a menu-driven program -
# cm to ft
# km to miles
# USD to PKR
# exit
while True:
    choice = int(input("""1. cm to ft
2. km to miles
3. USD to PKR
4. exit
Enter (1 - 4): """))

    if choice == 1:
        cm = float(input("Enter the cm: "))
        print(cm, "cm =", cm * 0.0328084, "ft")
    elif choice == 2:
        km = float(input("Enter the km: "))
        print(km, "km =", km / 1.609, "miles")
    elif choice == 3:
        usd = float(input("Enter the amount of USD: "))
        print(usd, "USD =", usd * 276.37, "rupees")
    elif choice == 4:
        print("Exiting... Thanks for using our service.")
        break
    else:
        print("Please enter a valid choice.")
