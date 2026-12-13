"""Тести задачі 11.1."""

import pytest

from project.task_11_1.book import Book
from project.task_11_1.library import Library
from project.task_11_1.library_error import LibraryError
from project.task_11_1.member import Member


def make_library() -> tuple[Library, Member, Book]:
    """Бібліотека з однією книгою та читачем."""
    library, member, book = Library(), Member("Оля"), Book("Кобзар", "Шевченко")
    library.add_book(book)
    library.register(member)
    return library, member, book


def test_lend_and_return():
    library, member, book = make_library()
    loan = library.lend(member, "Кобзар")
    assert (loan.member, loan.book, book.available) == (member, book, False)
    library.return_book(loan)
    assert book.available
    assert library.loans == (loan,)
    assert library.active_loans == ()


def test_already_lent_and_second_copy():
    library, member, _ = make_library()
    library.lend(member, "Кобзар")
    with pytest.raises(LibraryError):
        library.lend(member, "Кобзар")
    library.add_book(Book("Кобзар", "Шевченко"))
    assert library.lend(member, "Кобзар")


@pytest.mark.parametrize("title, registered", [("Немає", True), ("Кобзар", False)])
def test_lend_errors(title, registered):
    library, member, _ = make_library()
    reader = member if registered else Member("Оля")
    with pytest.raises(LibraryError):
        library.lend(reader, title)


def test_double_return_and_bad_data():
    library, member, _ = make_library()
    loan = library.lend(member, "Кобзар")
    library.return_book(loan)
    with pytest.raises(LibraryError):
        library.return_book(loan)
    with pytest.raises(ValueError):
        Book("  ", "Автор")
    with pytest.raises(TypeError):
        library.add_book("Кобзар")
