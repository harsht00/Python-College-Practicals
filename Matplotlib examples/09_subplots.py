import matplotlib.pyplot as plt
months = ["Jan", "Feb", "Mar", "Apr"]
sales = [10, 15, 13, 20]
expenses = [7, 9, 8, 12]
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].plot(months, sales, marker="o")
axes[0].set_title("Monthly Sales")
axes[0].set_xlabel("Month")
axes[0].set_ylabel("Sales")
axes[1].bar(months, expenses)
axes[1].set_title("Monthly Expenses")
axes[1].set_xlabel("Month")
axes[1].set_ylabel("Expenses")
plt.tight_layout()
plt.show()
