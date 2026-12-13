import pytest

from project.book import Book


def test_read_and_progress():
    b = Book("A", "B", 200)
    assert b.read(50) == 50
    assert b.progress() == 25
    assert not b.is_finished()


def test_read_not_beyond_last_page():
    b = Book("A", "B", 100, 90)
    assert b.read(50) == 10
    assert b.current_page == 100 and b.is_finished() and b.progress() == 100
    assert b.read(5) == 0


def test_invalid():
    with pytest.raises(ValueError):
        Book("", "B", 10)
    with pytest.raises(ValueError):
        Book("A", "B", 0)
    with pytest.raises(ValueError):
        Book("A", "B", 10, 11)
    with pytest.raises(ValueError):
        Book("A", "B", 10).read(-1)
    with pytest.raises(TypeError):
        Book("A", "B", 10).read(1.5)
