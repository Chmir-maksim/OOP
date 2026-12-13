"""Задача 1.10: бібліотека."""
from typing import Optional

from project.book import Book


class Library:
    """Бібліотека — колекція об'єктів Book."""

    def __init__(self) -> None:
        self.books: list[Book] = []

    def add(self, book: Book) -> None:
        """Додає книгу."""
        if not isinstance(book, Book):
            raise TypeError("можна додавати лише об'єкти Book")
        self.books.append(book)

    def find(self, author: str) -> list[Book]:
        """Список книг заданого автора."""
        if not isinstance(author, str):
            raise TypeError("author має бути рядком")
        return [b for b in self.books if b.author == author]

    def total_pages(self) -> int:
        """Сумарна кількість сторінок."""
        return sum(b.pages for b in self.books)

    def longest(self) -> Optional[Book]:
        """Найдовша книга (None, якщо бібліотека порожня)."""
        return max(self.books, key=lambda b: b.pages) if self.books else None
