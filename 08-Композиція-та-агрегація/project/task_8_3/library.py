"""Бібліотека."""

from collections.abc import Iterable

from project.task_8_3.book import Book


class Library:
    """Бібліотека (зв'язок з Book: агрегація).

    Книги створюються зовні та продовжують жити після знищення бібліотеки.
    """

    def __init__(self, books: Iterable[Book] = ()) -> None:
        """Створити бібліотеку та за потреби додати книги."""
        self._books: list[Book] = []
        for book in books:
            self.add(book)

    def add(self, book: Book) -> None:
        """Прийняти вільну книгу."""
        if not isinstance(book, Book):
            raise TypeError("Очікується Book")
        book._claim(self)
        self._books.append(book)

    def remove(self, title: str) -> Book:
        """Віддати першу книгу з такою назвою; ValueError, якщо її немає."""
        if not isinstance(title, str):
            raise TypeError("Назва має бути рядком")
        for index, book in enumerate(self._books):
            if book.title == title:
                del self._books[index]
                book._release()
                return book
        raise ValueError(f"Книги «{title}» немає в бібліотеці")

    def books(self) -> tuple[Book, ...]:
        """Книги бібліотеки (лише для читання)."""
        return tuple(self._books)
