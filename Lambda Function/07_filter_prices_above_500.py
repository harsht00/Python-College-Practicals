# Intermediate: use filter() with lambda
prices = [120, 750, 499, 1200, 350, 890]

expensive_prices = list(filter(lambda price: price > 500, prices))
print("Prices above Rs. 500:", expensive_prices)
