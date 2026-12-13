"""Тести задачі 7.1."""

import math

import pytest

from project.task_7_1.circle import Circle
from project.task_7_1.rect import Rect
from project.task_7_1.shape import Shape


def test_area_perimeter_describe() -> None:
    """Обидві реалізації рахують і описують себе."""
    assert (Rect(3, 4).area(), Rect(3, 4).perimeter()) == (12, 14)
    assert Circle(1).area() == pytest.approx(math.pi)
    assert Rect(3, 4).describe() == "Rect: площа=12.00, периметр=14.00"
    assert Circle(1).describe().startswith("Circle:")


def test_small_size_boundary() -> None:
    """Дуже малий додатний розмір допустимий."""
    assert Rect(1e-9, 1).area() == pytest.approx(1e-9)


@pytest.mark.parametrize("value", [0, -1, math.inf, math.nan])
def test_invalid_value(value: float) -> None:
    """Нуль, від'ємні та нескінченні розміри відхиляються."""
    with pytest.raises(ValueError):
        Circle(value)


def test_invalid_type_and_abstract() -> None:
    """Нечислові дані та пряме створення Shape — TypeError."""
    with pytest.raises(TypeError):
        Rect("3", 4)
    with pytest.raises(TypeError):
        Shape()
