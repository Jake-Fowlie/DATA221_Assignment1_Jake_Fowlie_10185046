"""
Question 8: Pandas DataFrame with Computed Column
Creates DataFrame from given data
adds "Total" = A + B + C
Prints results
"""

import pandas as pd

data = {
    "A": [1, 2, 2, 1],
    "B": [3.1, 4.2, 1.5, 6.3],
    "C": [800, 150, 400, 210]
}

df = pd.DataFrame(data)

df["Total"] = df["A"] + df["B"] + df["C"]

print(df)