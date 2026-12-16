class Fraction:
    def __init__(self, numerator, denominator):
        if denominator == 0:
            raise ValueError("Denominator cannot be zero")
        self.numerator, self.denominator = numerator, denominator
    def __truediv__(self, other):
        if other.numerator == 0:
            raise ZeroDivisionError("Cannot divide by zero fraction")
        return Fraction(self.numerator * other.denominator,
                        self.denominator * other.numerator)
    def __str__(self):
        return f"{self.numerator}/{self.denominator}"

print("Division:", Fraction(2, 3) / Fraction(4, 5))
