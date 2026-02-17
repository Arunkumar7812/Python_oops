class Book:
    def __init__(self):
        self.available = True

    def borrow(self):
        if self.available:
            self.available = False
            print("Book Borrowed")
        else:
            print("Book Not Available")

book = Book()
book.borrow()
