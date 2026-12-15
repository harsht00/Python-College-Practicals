import pandas as pd
df = pd.DataFrame({"Name":["Aarav","Sana","Rohan","Meera"],"Course":["MCA","MBA","MCA","BCA"],"Marks":[78,91,62,85]})
print("Selected columns:")
print(df[["Name","Marks"]])
print("\nMarks >= 75:")
print(df[df["Marks"] >= 75])
print("\nSorted by marks:")
print(df.sort_values("Marks", ascending=False))
