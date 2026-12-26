class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __lt__(self, other):
        return self.marks < other.marks

s1 = Student("Aarav", 78)
s2 = Student("Harsh", 91)

if s1 < s2:
    print(s2.name, "has higher marks.")
else:
    print(s1.name, "has higher or equal marks.")
