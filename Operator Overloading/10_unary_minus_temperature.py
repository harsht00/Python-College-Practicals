class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius
    def __neg__(self):
        return Temperature(-self.celsius)
    def __str__(self):
        return f"{self.celsius} degrees Celsius"

temp = Temperature(25)
print("Original:", temp)
print("Unary minus:", -temp)
