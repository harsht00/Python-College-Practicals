#Creating series with custom index
import pandas as pd
marks = pd.Series([78,82,72,86], 
index=["Python","DSA","ADBMS","NT"])
print (marks)