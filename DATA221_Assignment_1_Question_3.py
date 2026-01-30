"""
Question 3: Safe Function Application
Power function x**y, processes pairs [x,y], skips negative y
prints valid results list.
Uses argument unpacking in for loop
"""

def power(x, y):
    return x ** y

pairs = [[5, 2], [3, -1], [4, 3], [2, 0]]
results = []

for x, y in pairs:
    if y < 0:
        continue
    result = power(x, y)
    results.append(result)

print(results)
