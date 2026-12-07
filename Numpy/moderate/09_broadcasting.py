import numpy as np

# Add a different tax amount to each product row.
prices = np.array([
    [100, 200, 300],
    [150, 250, 350],
    [80, 180, 280]
])

tax = np.array([5, 10, 15])

print("Original prices:\n", prices)
print("\nTax for each column:", tax)
print("\nPrices after adding tax using broadcasting:\n", prices + tax)

# Subtract each row's average from that row.
row_averages = np.mean(prices, axis=1, keepdims=True)
print("\nEach row centred around its average:\n", prices - row_averages)
