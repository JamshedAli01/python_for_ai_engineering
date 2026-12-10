population = 10000
# 10% increase per year

# population of 9th year:
# x + 0.1*x = 10000
# x = 10000/ 1.1 -> population = population / 1.1

# population for last 10 years
for i in range(10, 0, -1):
    print(i, population)
    population = population / 1.1