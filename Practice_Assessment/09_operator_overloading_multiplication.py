class Price:
    def __init__(self, amount):
        self.amount = amount

    def __mul__(self, quantity):
        return self.amount * quantity

item = Price(150)
quantity = 4
print("Total price:", item * quantity)
