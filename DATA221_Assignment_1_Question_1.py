"""
Question 1: Controlled Multiplication Loop
Multiplies consecutive integers starting from 1 until product exceeds
threshold.
Prints final product and the integer that cause it to exceed threshold.
"""

threshold = 100
product = 1
currentNumber = 1

while product <= threshold:
    product = product * currentNumber
    currentNumber += 1

print(f"Final product is: ", product, "Integer that caused exceed is: ", currentNumber - 1)