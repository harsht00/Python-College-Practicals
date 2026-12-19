import matplotlib.pyplot as plt
products = ["Laptop", "Phone", "Tablet", "Watch"]
sales = [15, 30, 12, 20]
plt.bar(products, sales)
plt.title("Product Sales")
plt.xlabel("Product")
plt.ylabel("Units Sold")
plt.show()
