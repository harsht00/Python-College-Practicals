class Student:
    def __init__(self, name, marks):
        self.name, self.marks = name, marks
    def __lt__(self, other):
        return self.marks < other.marks
    def __gt__(self, other):
        return self.marks > other.marks

a, b = Student("Aarav", 78), Student("Sana", 91)
print("Aarav has fewer marks:", a < b)
print("Aarav has more marks:", a > b)
