"""Тести задачі 10.6."""

import pytest

from project.task_10_6.sorted_list import SortedList


def test_add_remove_and_protocols() -> None:
    """Порядок зберігається після додавання та видалення."""
    items = SortedList([5, 1, 3])
    items.add(2)
    items.add(3)
    items.remove(5)
    assert list(items) == [1, 2, 3, 3]
    assert (len(items), items[0], items[-1], items[1:3]) == (4, 1, 3, [2, 3])
    assert repr(items) == "SortedList([1, 2, 3, 3])"


def test_contains() -> None:
    """Пошук, зокрема за межами та з чужим типом."""
    items = SortedList([10, 20, 30])
    assert 10 in items and 30 in items
    assert 5 not in items and 25 not in items and 35 not in items
    assert "10" not in items


def test_empty() -> None:
    """Порожня колекція."""
    items = SortedList()
    assert len(items) == 0 and 1 not in items
    with pytest.raises(ValueError):
        items.remove(1)
    with pytest.raises(IndexError):
        items[0]


def test_invalid_values() -> None:
    """Несумісні значення не псують колекцію."""
    items = SortedList([1])
    for value in ("a", None):
        with pytest.raises(TypeError):
            items.add(value)
    with pytest.raises(ValueError):
        items.add(float("nan"))
    with pytest.raises(ValueError):
        items.remove("a")
    assert list(items) == [1]
