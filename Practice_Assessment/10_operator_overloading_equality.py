class Product:
    def __init__(self, product_id, name):
        self.product_id = product_id
        self.name = name

    def __eq__(self, other):
        return self.product_id == other.product_id

p1 = Product(101, "Keyboard")
p2 = Product(101, "Gaming Keyboard")
p3 = Product(102, "Mouse")

print(p1 == p2)  # True: same product ID
print(p1 == p3)  # False: different product IDs
