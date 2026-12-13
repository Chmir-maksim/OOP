"""Тести для Rectangle."""
import pytest

from project.rectangle import Rectangle


def test_area_perimeter():
    """Звичайний випадок."""
    r = Rectangle(3, 4)
    assert r.area == 12
    assert r.perimeter == 14


def test_update_sides():
    """Зміна сторін оновлює обчислювані значення."""
    r = Rectangle(1, 1)
    r.width = 5
    r.height = 2
    assert r.area == 10


def test_non_positive_rejected():
    """Нуль і від'ємні значення — ValueError."""
    with pytest.raises(ValueError):
        Rectangle(0, 1)
    r = Rectangle(1, 1)
    with pytest.raises(ValueError):
        r.height = -2


def test_computed_read_only():
    """area і perimeter лише для читання."""
    r = Rectangle(1, 1)
    with pytest.raises(AttributeError):
        r.area = 5
