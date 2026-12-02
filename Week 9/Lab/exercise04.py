class Book:
    def __init__(self, title, author, is_available):
        self.title = title # book title, e.g. "1984"
        self.author = author # author's name, e.g. "George Orwell"
        self.is_available = is_available # boolean, True/False

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def borrow_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower(): # case-insensitive comparison
                if book.is_available:
                    book.is_available = False # change the book's availability status
                    print(f'You borrowed "{book.title}" by {book.author}.')
                else:
                    print(f'"{book.title}" is not available for borrowing.')
                return
        print(f'"{title}" was not found in the library.')

    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if not book.is_available:
                    book.is_available = True
                    print(f'You returned "{book.title}" by {book.author}.')
                else:
                    print(f'"{book.title}" was not borrowed.')
                return
        print(f'"{title}" was not found in the library.')

    def display_book(self):
        if not self.books:
            print("The library has no books.")
            return

        for book in self.books:
            status = "Available" if book.is_available else "Not available"
            print(f'"{book.title}" by {book.author} - {status}')


# create instances of Book
book1 = Book("1984", "George Orwell", True)
book2 = Book("Python 101", "Guido van Rossum", True)
book3 = Book("Data Science Handbook", "Jake VanderPlas", False)

# Create an empty library
library = Library() # create an empty library object

# Add books to the library
library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

library.display_book()

library.borrow_book("1984") # borrowing available book
library.borrow_book("1984") # the book should not be available for borroiwng again
library.return_book("1984") # return book
