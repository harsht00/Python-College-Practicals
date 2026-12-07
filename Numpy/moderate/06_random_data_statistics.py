import numpy as np

# A fixed seed makes the random results repeatable.
np.random.seed(42)
daily_sales = np.random.randint(100, 501, size=14)

print("Sales for 14 days:", daily_sales)
print("Total sales:", np.sum(daily_sales))
print("Average daily sales:", np.mean(daily_sales))
print("Median daily sales:", np.median(daily_sales))
print("Standard deviation:", np.std(daily_sales))
print("Best sales day index:", np.argmax(daily_sales))
print("Days with sales above average:", np.where(daily_sales > np.mean(daily_sales))[0])
