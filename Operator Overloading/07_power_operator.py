class Number:
    def __init__(self, value):
        self.value = value
    def __pow__(self, power):
        return Number(self.value ** power)
    def __str__(self):
        return str(self.value)

print("Power result:", Number(3) ** 4)
