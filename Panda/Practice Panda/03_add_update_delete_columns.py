import pandas as pd
df = pd.DataFrame({"Name":["Aarav","Sana","Rohan"],"Marks":[78,91,62]})
df["Result"] = df["Marks"].apply(lambda x: "Pass" if x >= 40 else "Fail")
df.loc[df["Name"] == "Rohan", "Marks"] = 68
df["Bonus"] = 5
df["Final Marks"] = df["Marks"] + df["Bonus"]
print(df)
df = df.drop(columns=["Bonus"])
print("\nAfter deleting Bonus:")
print(df)
