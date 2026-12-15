import pandas as pd
students = pd.DataFrame({"StudentID":[101,102,103,104],"Name":["Aarav","Sana","Rohan","Meera"]})
results = pd.DataFrame({"StudentID":[101,102,103,105],"Marks":[78,91,68,84]})
print("Inner merge:")
print(pd.merge(students, results, on="StudentID", how="inner"))
print("\nLeft merge:")
print(pd.merge(students, results, on="StudentID", how="left"))
