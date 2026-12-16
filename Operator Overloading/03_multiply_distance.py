class Distance:
    def __init__(self, metres):
        self.metres = metres
    def __mul__(self, factor):
        return Distance(self.metres * factor)
    def __str__(self):
        return f"{self.metres} metres"

distance = Distance(12)
print("Scaled distance:", distance * 3)
