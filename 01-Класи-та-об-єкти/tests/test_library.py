import pytest

from project.book import Book
from project.library import Library


def make_lib() -> Library:
    lib = Library()
    lib.add(Book("A", "Автор1", 100))
    lib.add(Book("B", "Автор2", 300))
    lib.add(Book("C", "Автор1", 50))
    return lib


def test_find_total_longest():
    lib = make_lib()
    assert [b.title for b in lib.find("Автор1")] == ["A", "C"]
    assert lib.total_pages() == 450
    assert lib.longest().title == "B"


def test_empty_library():
    lib = Library()
    assert lib.total_pages() == 0 and lib.longest() is None and lib.find("X") == []


def test_invalid_and_independence():
    lib = Library()
    with pytest.raises(TypeError):
        lib.add("книга")
    other = make_lib()
    assert lib.total_pages() == 0 and other.total_pages() == 450
