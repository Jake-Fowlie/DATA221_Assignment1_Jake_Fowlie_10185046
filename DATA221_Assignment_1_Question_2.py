"""
Question 2: Nested Dictionary from Strings
Takes list of strings as input, returns dictionary with keys "length" and "parity
"""


def string_stats(string_list):
    result = {}
    for string in string_list:
        length = len(string)
        parity = "even" if (length % 2) == 0 else "odd"

        inner_dictionary = {"length": length, "parity": parity}
        result[string] = inner_dictionary

    return result

print(string_stats(["data", "science"]))

