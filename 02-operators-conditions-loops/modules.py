# Modules:
# 1. match
# 2. keywords
# 3. random
# 4. datetime

import math # 1. This is the maths module
print(math.factorial(5))

import keyword # 2. Contains the keywords
print(keyword.kwlist)

import random # 3. This generates random numbers
print(random.randint(100, 455))

import datetime # 4. Tells the date and time
print(datetime.datetime.now())

# How to check which modules are present in the python:
help("modules")