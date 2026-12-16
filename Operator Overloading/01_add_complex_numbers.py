class ComplexNumber:
    def __init__(self, real, imag):
        self.real, self.imag = real, imag
    def __add__(self, other):
        return ComplexNumber(self.real + other.real, self.imag + other.imag)
    def __str__(self):
        return f"{self.real} + {self.imag}i"

a, b = ComplexNumber(4, 5), ComplexNumber(2, 3)
print("Addition:", a + b)
