#rename a column
import pandas as pd
data = {'Name': ['Alice', 'Bob', 'Charlie', 'David'],
        'Python': [78, 82, 72, 86],
        'DSA': [38, 70, 72, 75],
        'ADBMS': [88, 92, 85, 74],
        'NT': [35, 55, 42, 63]}
df = pd.DataFrame(data)
print(df)
df.rename(columns={'NT': 'Net Tech'},inplace=True)
print(df)
df.drop(columns=['DSA'],inplace=True)
print(df)