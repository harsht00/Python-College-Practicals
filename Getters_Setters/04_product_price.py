class Product:
    def __init__(self, price):
        self.__price = 1
        self.set_price(price)
    def get_price(self):
        return self.__price
    def set_price(self, price):
        if price > 0:
            self.__price = price
        else:
            print("Price must be positive")

p = Product(1200)
print(p.get_price())
p.set_price(1500)
print(p.get_price())
