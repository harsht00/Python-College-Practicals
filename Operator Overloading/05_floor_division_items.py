class ItemCount:
    def __init__(self, count):
        self.count = count
    def __floordiv__(self, items_per_box):
        return self.count // items_per_box

stock = ItemCount(50)
print("Complete boxes:", stock // 8)
print("Items left:", stock.count % 8)
