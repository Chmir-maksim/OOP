"""Тести задачі 6.1."""

import math

import pytest

from project.task_6_1.circle import Circle
from project.task_6_1.rectangle import Rectangle
from project.task_6_1.shape import Shape
from project.task_6_1.shape_utils import largest, sort_by_area, total_area
from project.task_6_1.triangle import Triangle


def test_total_largest_sort() -> None:
    """Різні фігури обробляються через спільний інтерфейс."""
    circle, rectangle, triangle = Circle(1), Rectangle(3, 4), Triangle(3, 4, 5)
    shapes = [rectangle, circle, triangle]
    assert total_area(shapes) == pytest.approx(math.pi + 18)
    assert largest(shapes) is rectangle
    assert sort_by_area(shapes) == [circle, triangle, rectangle]
    assert shapes == [rectangle, circle, triangle]
    assert triangle.perimeter() == 12


def test_empty() -> None:
    """Порожній набір: нульова площа, але найбільшої фігури немає."""
    assert total_area([]) == 0
    assert sort_by_area([]) == []
    with pytest.raises(ValueError):
        largest([])


@pytest.mark.parametrize("sides", [(1, 2, 3), (0, 1, 1), (-1, 2, 2)])
def test_bad_triangle(sides: tuple[int, int, int]) -> None:
    """Вироджені та від'ємні сторони відхиляються."""
    with pytest.raises(ValueError):
        Triangle(*sides)


def test_bad_types() -> None:
    """Неправильні типи та створення абстрактного класу."""
    with pytest.raises(TypeError):
        Circle("1")
    with pytest.raises(TypeError):
        total_area([1])
    with pytest.raises(TypeError):
        Shape()
