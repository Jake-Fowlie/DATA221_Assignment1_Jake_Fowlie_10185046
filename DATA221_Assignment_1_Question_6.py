"""
Question 6: Distribution Analysis
Returns sorted dictionary {unique_value: % of list <= value} for cumulative
distribution of list.
"""

def cumulative_distribution(numbers_list):
    n = len(numbers_list)
    unique_values = sorted(list(set(numbers_list)))
    result_dictionary = {}
    for key in unique_values:
        count = sum(1 for x in numbers_list if x <= key)
        percentage = (count / n) * 100
        result_dictionary[key] = percentage

    return result_dictionary

numbers = [3, 1, 2,3 ,4, 2]
print(cumulative_distribution(numbers))