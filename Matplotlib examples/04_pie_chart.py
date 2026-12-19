import matplotlib.pyplot as plt
expenses = [4000, 2500, 1500, 2000]
categories = ["Rent", "Food", "Travel", "Other"]
plt.pie(expenses, labels=categories, autopct="%1.1f%%", startangle=90)
plt.title("Monthly Expense Distribution")
plt.axis("equal")
plt.show()
