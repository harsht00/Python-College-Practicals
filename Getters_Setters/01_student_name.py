class Student:
    def __init__(self, name):
        self.__name = name
    def get_name(self):
        return self.__name
    def set_name(self, name):
        self.__name = name

s = Student("Harsh")
print(s.get_name())
s.set_name("Swaraj")
print(s.get_name())
