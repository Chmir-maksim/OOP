"""Тести задачі 5.4."""

import pytest

from project.task_5_4.rectangle import Rectangle
from project.task_5_4.shape import Shape
from project.task_5_4.square import Square


def test_area() -> None:
    """Площа прямокутника та квадрата."""
    assert Rectangle(3, 4).area() == 12
    assert Square(5).area() == 25


def test_hierarchy() -> None:
    """Square є Rectangle і Shape з однаковими сторонами."""
    square = Square(2)
    assert isinstance(square, Rectangle) and isinstance(square, Shape)
    assert square.width == square.height == square.side == 2
    assert not isinstance(Rectangle(2, 2), Square)


def test_small_side() -> None:
    """Дуже мала додатна сторона допустима."""
    assert Square(1e-3).area() == pytest.approx(1e-6)


@pytest.mark.parametrize("side", [0, -1, float("nan"), float("inf")])
def test_invalid_value(side: float) -> None:
    """Недодатні та нескінченні сторони відхиляються."""
    with pytest.raises(ValueError):
        Square(side)


def test_invalid_type_and_immutability() -> None:
    """Нечислова сторона та зміна сторони заборонені."""
    with pytest.raises(TypeError):
        Rectangle("3", 4)  # type: ignore[arg-type]
    with pytest.raises(AttributeError):
        Square(2).width = 5  # type: ignore[misc]
    with pytest.raises(TypeError):
        Shape()  # type: ignore[abstract]
