# Difficult: use reduce() and lambda to multiply all values
from functools import reduce

numbers = [2, 3, 4, 5]

product = reduce(lambda result, number: result * number, numbers)
print("Product:", product)
