"""Читач."""

from project.task_8_3.book import Book
from project.task_8_3.library import Library


class Reader:
    """Читач (зв'язок з Book: агрегація; з Library: залежність)."""

    def __init__(self, name: str) -> None:
        """Створити читача без книг."""
        if not isinstance(name, str):
            raise TypeError("Ім'я має бути рядком")
        if not name.strip():
            raise ValueError("Ім'я не може бути порожнім")
        self._name = name
        self._books: list[Book] = []

    @property
    def name(self) -> str:
        """Ім'я читача."""
        return self._name

    def books(self) -> tuple[Book, ...]:
        """Книги на руках (лише для читання)."""
        return tuple(self._books)

    def borrow(self, library: Library, title: str) -> Book:
        """Перенести книгу з бібліотеки до читача."""
        if not isinstance(library, Library):
            raise TypeError("Очікується Library")
        book = library.remove(title)
        book._claim(self)
        self._books.append(book)
        return book

    def give_back(self, library: Library, title: str) -> Book:
        """Повернути книгу в бібліотеку; ValueError, якщо її немає на руках."""
        if not isinstance(library, Library):
            raise TypeError("Очікується Library")
        for index, book in enumerate(self._books):
            if book.title == title:
                del self._books[index]
                book._release()
                library.add(book)
                return book
        raise ValueError(f"Читач не має книги «{title}»")
