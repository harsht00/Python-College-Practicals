class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y)
    def __str__(self):
        return f"({self.x}, {self.y})"

print("Difference:", Point(12, 9) - Point(5, 4))
