"""Тести задачі 6.6."""

import pytest

from project.task_6_6.calculator import Calculator
from project.task_6_6.describe import describe


@pytest.mark.parametrize(
    "value, start",
    [
        (5, "Ціле"),
        (2.5, "Дійсне"),
        ("ab", "Рядок"),
        ([], "Список з 0"),
        ({}, "Словник з 0"),
        (None, "Невідомий"),
    ],
)
def test_describe(value: object, start: str) -> None:
    """Кожен тип має свою реалізацію."""
    assert describe(value).startswith(start)


def test_add() -> None:
    """Числа складаються, рядки склеюються, один аргумент повертається."""
    calculator = Calculator()
    assert calculator.add(1, 2, 3.5) == 6.5
    assert calculator.add("по", "лі") == "полі"
    assert calculator.add(0) == 0


@pytest.mark.parametrize("args", [(1, "2"), (True, 1), ([1], [2])])
def test_add_bad_types(args: tuple) -> None:
    """Змішані та непідтримувані типи."""
    with pytest.raises(TypeError):
        Calculator().add(*args)


def test_add_without_args() -> None:
    """Без аргументів — ValueError."""
    with pytest.raises(ValueError):
        Calculator().add()
