import random
jackpot = random.randint(100, 200)
guess = int(input("Guess the number: "))
count = 1
while guess != jackpot:
    if guess < jackpot:
        print("Wrong! Guess higher.")
    elif guess > jackpot:
        print("Wrong! Guess lower.")

    guess = int(input("Guess the number: "))
    count += 1

else:
    print("Correct Guess!")
    print("Count = ", count)