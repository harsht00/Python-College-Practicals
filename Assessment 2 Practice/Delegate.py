class Printer:
    def print_doc(self):
        print("Document is printing")

class Computer:
    def __init__(self):
        self.print = Printer()

    def print_file(self):
        self.print.print_doc()

c = Computer()
c.print_file()