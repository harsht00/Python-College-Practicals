class Book:
    def __init__(self,book_id,book_name):
        self.book_id = book_id
        self.book_name = book_name

    def display(self):
        print("Book ID: ",self.book_id)
        print("Book Name: ",self.book_name)

class Library:
    def __init__(self):
        self.books = []

    def add_books(self,book):
        self.books.append(book)

    def display(self):
        for b in self.books:
            b.display()

b1= Book(1,"Bible")
b2= Book(2,"Bhagvat Gita")

a = Library()
a.add_books(b1)
a.add_books(b2)
a.display()