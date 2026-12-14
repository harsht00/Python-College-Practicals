#Row operations
import pandas as pd
data = {'Name': ['Alice', 'Bob', 'Charlie', 'David'],
        'Python': [78, 82, 72, 86],
        'DSA': [38, 70, 72, 75],
        'ADBMS': [88, 92, 85, 74],
        'NT': [35, 55, 42, 63]}
df = pd.DataFrame(data)
print(df)
print()
print(df.loc[0]) # selecting first row
print()
print(df.loc[0:2]) # selecting first three rows
print()
print(df.loc[0,"Python"]) # selecting first row and first column