class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = 0
        self.set_marks(marks)
    def get_marks(self):
        return self.__marks
    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Marks must be from 0 to 100")
    def grade(self):
        if self.__marks >= 75:
            return "Distinction"
        elif self.__marks >= 60:
            return "First Class"
        elif self.__marks >= 40:
            return "Pass"
        return "Fail"

s = Student("Harsh", 82)
print(s.get_marks(), s.grade())
s.set_marks(35)
print(s.get_marks(), s.grade())
