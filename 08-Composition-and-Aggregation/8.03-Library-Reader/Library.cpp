class Book:
    def __init__(self, title):
        self.title = title

    def __repr__(self):
        return self.title


class Library:
    def __init__(self, books):
        self.books = list(books)

    def show_books(self):
        return self.books


class Reader:
    def __init__(self, name):
        self.name = name
        self.books = []

    def borrow(self, library, title):
        for book in library.books:
            if book.title == title:
                self.books.append(book)
                library.books.remove(book)
                print(f"{self.name} взяв книгу: {title}")
                return

        print("Книгу не знайдено")

    def give_back(self, library, book):
        if book in self.books:
            self.books.remove(book)
            library.books.append(book)


book1 = Book("Python")
book2 = Book("Java")
book3 = Book("C++")

library = Library([book1, book2, book3])
reader = Reader("Максим")

reader.borrow(library, "Python")

print("Книги читача:", reader.books)
print("Книги бібліотеки:", library.show_books())

del library

print("Після видалення бібліотеки:")
print("Книги читача:", reader.books)
print("Назва книги:", reader.books[0].title)
