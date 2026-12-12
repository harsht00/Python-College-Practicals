class Rectangle:
    def __init__(self, length, width):
        self.__length = 1
        self.__width = 1
        self.set_length(length)
        self.set_width(width)
    def get_length(self):
        return self.__length
    def set_length(self, value):
        if value > 0:
            self.__length = value
    def get_width(self):
        return self.__width
    def set_width(self, value):
        if value > 0:
            self.__width = value
    def area(self):
        return self.__length * self.__width

r = Rectangle(10, 5)
print("Area:", r.area())
r.set_width(8)
print("Updated area:", r.area())
