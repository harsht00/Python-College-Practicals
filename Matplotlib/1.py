import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

students = np.array(["Charu", "Bharat", "Swara", "Ashish", "Rohan"])

marks = np.array([
    [78, 85, 94, 82],
    [89, 35, 96, 79],
    [63, 65, 28, 69],
    [56, 38, 71, 63],
    [86, 69, 76, 89]
])

subjects = ["Python", "DSA", "ADBMS", "NT"]

print(marks)
print(subjects)

sub_avg = marks.mean(axis=0)
std_avg = marks.mean(axis=1)

print("Subject wise average:", sub_avg)
print("Student wise average:", std_avg)


# 1. Line Graph - Subject wise average
plt.plot(
    subjects, sub_avg,
    color="blue",
    marker="o",
    linestyle="-",
    linewidth=2,
    markersize=8
)

plt.title("Subject wise average")
plt.xlabel("Subjects")
plt.ylabel("Average marks")
plt.ylim(0, 100)
plt.grid(True)
plt.show()


# 2. Bar Chart - Student wise average
plt.bar(
    students,
    std_avg,
    color=["blue", "green", "orange", "purple", "cyan"]
)

plt.title("Student wise average")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(axis="y")
plt.show()


# 3. Multiple Line Plots
plt.plot(subjects, marks[0], marker="o", label="Charu")
plt.plot(subjects, marks[1], marker="s", label="Bharat")
plt.plot(subjects, marks[2], marker="^", label="Swara")
plt.plot(subjects, marks[3], marker="d", label="Ashish")
plt.plot(subjects, marks[4], marker="*", label="Rohan")

plt.title("Subject wise student performance")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.legend()
plt.grid(True)
plt.ylim(0, 100)
plt.show()


# 4. Scatter Plot - Subject wise average
plt.scatter(
    np.arange(len(subjects)),
    sub_avg,
    color="orange",
    s=100
)

plt.title("Subject Average Scatter Plot")
plt.xlabel("Subject Number")
plt.ylabel("Average Marks")
plt.xticks(np.arange(len(subjects)), subjects)
plt.grid(True)
plt.show()


# 5. Scatter Plot - Study hours vs Marks
study_hrs = np.array([1, 2, 3, 4, 5, 6, 7])
stud_marks = np.array([40, 78, 56, 85, 60, 96, 74])

plt.scatter(study_hrs, stud_marks, color="green")

plt.title("Study hours vs Marks")
plt.xlabel("Study hours")
plt.ylabel("Marks")
plt.grid(True)
plt.show()


# 6. Histogram - Distribution of student marks
all_marks = marks.flatten()

plt.hist(
    all_marks,
    bins=5,
    color="skyblue",
    edgecolor="black"
)

plt.title("Distribution of student marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()


# Read Sales Dataset
df = pd.read_csv("sales.csv")

df["Revenue"] = df["Quantity"] * df["Price"]

print(df)


# 7. Bar Chart - Category wise revenue
cat_revenue = df.groupby("Category")["Revenue"].sum()

print(cat_revenue)

cat_revenue.plot(
    kind="bar",
    color="skyblue",
    edgecolor="black"
)

plt.title("Category wise revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()


# 8. Pie Chart - Category wise quantity sold
cat_qty = df.groupby("Category")["Quantity"].sum()

plt.pie(
    cat_qty,
    labels=cat_qty.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Category wise quantity sold")
plt.show()


# 9. Histogram - Product price distribution
plt.hist(
    df["Price"],
    bins=6,
    color="orange",
    edgecolor="green"
)

plt.title("Distribution of product price")
plt.xlabel("Product Price")
plt.ylabel("Number of products")
plt.show()


# 10. Scatter Plot - Quantity vs Revenue
plt.scatter(
    df["Quantity"],
    df["Revenue"],
    color="green",
    s=80
)

plt.title("Quantity vs Revenue")
plt.xlabel("Quantity")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()


# 11. Line Plot - Revenue by order
plt.plot(
    df["OrderID"],
    df["Revenue"],
    color="orange",
    marker="*"
)

plt.title("Revenue across orders")
plt.xlabel("OrderID")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()