import pandas as pd
data = {"Name":["Aarav","Sana","Rohan","Meera","Kabir"],"Python":[78,91,68,85,74],"DBMS":[82,88,72,79,81],"DSA":[75,95,65,90,70]}
pd.DataFrame(data).to_csv("student_marks.csv", index=False)
df = pd.read_csv("student_marks.csv")
subjects = ["Python","DBMS","DSA"]
df["Average"] = df[subjects].mean(axis=1)
df["Result"] = df["Average"].apply(lambda x: "Pass" if x >= 40 else "Fail")
print(df)
print("\nClass average:", round(df["Average"].mean(), 2))
print("\nTop performer:")
print(df.loc[df["Average"].idxmax()])
df.to_csv("student_performance_report.csv", index=False)
print("\nReport saved.")
