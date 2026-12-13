"""Тести задачі 6.8."""

import pytest

from project.task_6_8.box import Box
from project.task_6_8.largest import largest
from project.task_6_8.typed_list import TypedList


def test_largest_various_types() -> None:
    """Числа, рядки, власний клас і key."""
    assert largest([3, 9, 1]) == 9
    assert largest(["a", "c", "b"]) == "c"
    assert largest([Box(2), Box(7), Box(1)]) == Box(7)
    assert largest(["ааа", "б"], key=len) == "ааа"


def test_largest_bad_data() -> None:
    """Порожній набір, непорівнювані елементи, некоректний key."""
    assert largest([0]) == 0
    with pytest.raises(ValueError):
        largest([])
    with pytest.raises(TypeError):
        largest([1, "a"])
    with pytest.raises(TypeError):
        largest([1], key=5)


def test_typed_list() -> None:
    """Приймаються лише елементи заданого типу; списки незалежні."""
    first, second = TypedList(int, [1]), TypedList(int)
    first.append(2)
    first += [3]
    assert list(first) == [1, 2, 3]
    assert len(second) == 0


@pytest.mark.parametrize(
    "action",
    [
        lambda items: items.append("2"),
        lambda items: items.insert(0, 2.0),
        lambda items: items.extend([None]),
        lambda items: items.__setitem__(0, "x"),
        lambda items: items.__setitem__(slice(0, 1), ["x"]),
    ],
)
def test_typed_list_rejects(action) -> None:
    """Жоден шлях зміни не пропускає чужий тип."""
    items = TypedList(int, [1])
    with pytest.raises(TypeError):
        action(items)
    assert list(items) == [1]


def test_typed_list_bad_type() -> None:
    """Замість типу передано значення."""
    with pytest.raises(TypeError):
        TypedList(5)
