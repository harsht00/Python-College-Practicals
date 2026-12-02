class Personal:
    def __init__(self):
        self.name = input("Enter Name: ")

    def display_personal(self):
        print("Student Name:", self.name)


class Academic:
    def __init__(self):
        self.marks = float(input("Enter Marks: "))

    def display_academic(self):
        print("Student Marks:", self.marks)


class Student(Personal, Academic):
    def __init__(self):
        Personal.__init__(self)
        Academic.__init__(self)


        


s = Student()
s.display_personal()
s.display_academic()

