"""Тести задачі 5.8."""

import pytest

from project.task_5_8.book import Book
from project.task_5_8.eq_mixin import EqMixin
from project.task_5_8.point import Point
from project.task_5_8.repr_mixin import ReprMixin


def test_repr() -> None:
    """__repr__ будується за атрибутами."""
    assert repr(Point(1, 2)) == "Point(x=1, y=2)"
    assert repr(Book("T", "A", 2000)) == "Book(title='T', author='A', year=2000)"


def test_eq_and_types() -> None:
    """Рівність за атрибутами; різні типи не рівні."""
    point = Point(0, 0)
    assert isinstance(point, ReprMixin) and isinstance(point, EqMixin)
    assert point == Point(0, 0)
    assert point != Point(0, 1)
    assert point != Book("T", "A", 1)
    assert point != (0, 0)


def test_unhashable() -> None:
    """Змінювані об'єкти з __eq__ нехешовані."""
    with pytest.raises(TypeError):
        hash(Point(1, 1))


def test_invalid_data() -> None:
    """Некоректні дані відхиляються."""
    with pytest.raises(TypeError):
        Point("1", 2)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        Point(float("nan"), 0)
    with pytest.raises(ValueError):
        Book("", "A", 2000)
    with pytest.raises(ValueError):
        Book("T", "A", 0)
