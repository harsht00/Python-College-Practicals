class Student:
    def __init__(self,Name,RollNo,Course):
        self.Name = Name
        self.RollNo = RollNo
        self.Course = Course

    def display(self):
        print("Name: ",self.Name)
        print("RN: ",self.RollNo)
        print("Course: ",self.Course)

s1 = Student("HArsh",193,"Python")
s2 = Student("Yash",194,"Java")
s1.display()
s2.display()