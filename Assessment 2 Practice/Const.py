class Book:

    # Parameterized Constructor
    def __init__(self, Book_Id, Book_Name, Author):
        self.Book_Id = Book_Id
        self.Book_Name = Book_Name
        self.Author = Author
        print("Constructor called")

    # Display Method
    def display(self):
        print("Book ID:", self.Book_Id)
        print("Book Name:", self.Book_Name)
        print("Author:", self.Author)

    # Destructor
    def __del__(self):
        print("Book object destroyed")


# Creating objects
b1 = Book(101, "Python Programming", "XYZ")
b2 = Book(102, "Java Programming", "ABC")

print("\nFirst Book Details:")
b1.display()

print("\nSecond Book Details:")
b2.display()

print("\nDeleting first book:")
del b1

print("\nProgram completed")