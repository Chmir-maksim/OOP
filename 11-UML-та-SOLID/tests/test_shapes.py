"""Тести задачі 11.6."""

from dataclasses import FrozenInstanceError

import pytest

from project.task_11_6.rectangle import Rectangle
from project.task_11_6.shape import Shape
from project.task_11_6.square import Square
from project.task_11_6.stretch import stretch


def test_stretch_returns_new_rectangle():
    original = Rectangle(2, 3)
    assert stretch(original).area() == 20
    assert original == Rectangle(2, 3)


def test_substitution_as_shape():
    shapes: list[Shape] = [Rectangle(2, 3), Square(4), Square(0)]
    assert [shape.area() for shape in shapes] == [6, 16, 0]


def test_square_keeps_invariant():
    assert Square(2).with_side(3).area() == 9
    with pytest.raises(TypeError):
        stretch(Square(2))
    with pytest.raises(FrozenInstanceError):
        Square(2).side = 5


@pytest.mark.parametrize("make", [lambda: Square(-1), lambda: Rectangle(1, -1)])
def test_negative_sides(make):
    with pytest.raises(ValueError):
        make()
