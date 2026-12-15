import pandas as pd
marks = pd.Series([78, 85, 92, 67], name="Marks")
print("Series:")
print(marks)
students = pd.DataFrame({"Name":["Aarav","Sana","Rohan"],"Age":[21,22,20],"Marks":[78,85,92]})
print("\nDataFrame:")
print(students)
print("Shape:", students.shape)
