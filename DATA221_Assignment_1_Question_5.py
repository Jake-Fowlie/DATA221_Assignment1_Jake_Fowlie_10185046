"""
Question 5: Circle Area Comparison with Validation
circle_area_coverage(radius_of_circle_1, radius_of_circle_2): validates positive integers, returns
smaller_circle/larger_circle area %
Returns error message for invalid radii provided.
"""


import math

def circle_area_coverage(radius_of_circle_1, radius_of_circle_2):
    if not (isinstance(radius_of_circle_1, int) and isinstance(radius_of_circle_2, int) and radius_of_circle_1 > 0 and radius_of_circle_2 > 0):
        return "Invalid radii provided"

    area_of_circle_1 = math.pi * radius_of_circle_1**2
    area_of_circle_2 = math.pi * radius_of_circle_2**2

    smaller_circle = min(area_of_circle_1, area_of_circle_2)
    larger_circle = max(area_of_circle_1, area_of_circle_2)
    percentage = (smaller_circle/larger_circle) * 100

    return percentage

print(circle_area_coverage(8, 10))
print(circle_area_coverage(9, 10))