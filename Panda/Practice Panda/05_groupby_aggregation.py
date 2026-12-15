import pandas as pd
sales = pd.DataFrame({"Department":["Electronics","Clothing","Electronics","Clothing","Food","Food"],"Amount":[25000,1200,55000,1800,900,600]})
summary = sales.groupby("Department")["Amount"].agg(["count","sum","mean","max"])
print("Sales:")
print(sales)
print("\nDepartment summary:")
print(summary)
