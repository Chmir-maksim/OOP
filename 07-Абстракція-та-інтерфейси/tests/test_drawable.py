"""Тести задачі 7.5."""

import pytest

from project.task_7_5.circle import Circle
from project.task_7_5.drawable import Drawable
from project.task_7_5.label import Label
from project.task_7_5.render import render_all


def test_render_only_drawable() -> None:
    """Малюються лише відповідні протоколу об'єкти."""
    items = [Circle(2), 42, Label("Привіт"), None, "текст", Circle]
    assert render_all(items) == ["○ Коло r=2", "[Привіт]"]


def test_structural_typing() -> None:
    """Відповідність протоколу без наслідування."""
    assert isinstance(Circle(1), Drawable)
    assert Drawable not in Circle.__mro__
    assert Drawable not in Label.__mro__


def test_empty() -> None:
    """Порожній вхід дає порожній результат."""
    assert render_all([]) == []


def test_invalid_data_and_protocol() -> None:
    """Некоректні дані та пряме створення протоколу."""
    with pytest.raises(ValueError):
        Circle(0)
    with pytest.raises(TypeError):
        Label(5)
    with pytest.raises(TypeError):
        render_all(None)
    with pytest.raises(TypeError):
        Drawable()
