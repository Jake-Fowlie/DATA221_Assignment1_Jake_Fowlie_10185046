"""
Question 4: Sorted Search with Conditions
Sorts random values [0,1], finds first index >= random x,
prints sorted list/index/x
"""

from random import random

values = [random() for i in range(20)]
x = random()

values.sort()
first_index = -1
for index, value in enumerate(values):
    if value >= x:
        first_index = index
        break


print("Sorted values", values)
print("First matching index", first_index)
print("x", x)