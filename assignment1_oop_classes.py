# Assignment 1: Design your own class

class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.__is_checked_out = False  # Encapsulated attribute (private)

    def read(self):
        print(f"Reading '{self.title}' by {self.author}...")

    def checkout(self):
        if not self.__is_checked_out:
            self.__is_checked_out = True
            print(f"'{self.title}' has been checked out.")
        else:
            print(f"Sorry, '{self.title}' is already checked out.")

    def return_book(self):
        if self.__is_checked_out:
            self.__is_checked_out = False
            print(f"'{self.title}' has been returned.")
        else:
            print(f"'{self.title}' was not checked out.")

# Inheritance example
class LawBook(Book):
    def __init__(self, title, author, pages, area_of_law):
        super().__init__(title, author, pages)
        self.area_of_law = area_of_law

    def read(self):
        print(f"Studying '{self.title}' on {self.area_of_law} law by {self.author}...")

# Example usage
if __name__ == "__main__":
    book1 = Book("Things Fall Apart", "Chinua Achebe", 200)
    law_book = LawBook("Constitutional Law in Nigeria", "Ben Nwabueze", 450, "Constitutional")

    book1.read()
    book1.checkout()
    book1.return_book()

    law_book.read()
    law_book.checkout()