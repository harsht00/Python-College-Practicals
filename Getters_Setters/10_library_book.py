class Book:
    def __init__(self, title, available=True):
        self.__title = ""
        self.__available = True
        self.set_title(title)
        self.set_available(available)
    def get_title(self):
        return self.__title
    def set_title(self, title):
        if title.strip():
            self.__title = title
        else:
            print("Title cannot be empty")
    def get_available(self):
        return self.__available
    def set_available(self, status):
        if isinstance(status, bool):
            self.__available = status
        else:
            print("Status must be True or False")

book = Book("Python Basics")
print(book.get_title(), book.get_available())
book.set_available(False)
print(book.get_available())
