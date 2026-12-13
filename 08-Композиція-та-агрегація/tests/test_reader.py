"""Тести задачі 8.3."""

import gc
from weakref import ref

import pytest

from project.task_8_3.book import Book
from project.task_8_3.library import Library
from project.task_8_3.reader import Reader


def test_borrow_and_give_back() -> None:
    """Той самий об'єкт книги переходить до читача й назад."""
    book = Book("Кобзар", "Шевченко")
    library, reader = Library([book]), Reader("Анна")
    assert reader.borrow(library, "Кобзар") is book
    assert library.books() == () and reader.books() == (book,)
    reader.give_back(library, "Кобзар")
    assert library.books() == (book,) and reader.books() == ()


def test_books_survive_library() -> None:
    """Після знищення бібліотеки книга живе й може бути передана в іншу."""
    book = Book("Кобзар", "Шевченко")
    library = Library([book])
    watcher = ref(library)
    del library
    gc.collect()
    assert watcher() is None
    assert book.title == "Кобзар"
    assert Library([book]).books() == (book,)


def test_missing_books_and_invalid_data() -> None:
    """Порожня бібліотека, чужа книга та некоректні дані."""
    reader = Reader("Анна")
    with pytest.raises(ValueError):
        reader.borrow(Library(), "Кобзар")
    with pytest.raises(ValueError):
        reader.give_back(Library(), "Кобзар")
    with pytest.raises(TypeError):
        reader.borrow([], "Кобзар")
    with pytest.raises(TypeError):
        Library(["Кобзар"])
    with pytest.raises(ValueError):
        Book("", "Шевченко")
    with pytest.raises(ValueError):
        Reader(" ")


def test_book_is_in_one_place_only() -> None:
    """Книгу не можна продублювати ні в бібліотеках, ні поверх читача."""
    book = Book("Кобзар", "Шевченко")
    library, reader = Library([book]), Reader("Анна")
    with pytest.raises(ValueError):
        library.add(book)
    with pytest.raises(ValueError):
        Library([book])
    reader.borrow(library, "Кобзар")
    with pytest.raises(ValueError):
        library.add(book)
    assert library.books() == () and reader.books() == (book,)
