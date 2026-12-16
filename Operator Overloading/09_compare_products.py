class Product:
    def __init__(self, name, code):
        self.name, self.code = name, code
    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.code == other.code

p1 = Product("Laptop", "P101")
p2 = Product("Office Laptop", "P101")
p3 = Product("Keyboard", "P205")
print("p1 == p2:", p1 == p2)
print("p1 == p3:", p1 == p3)
