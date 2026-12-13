"""Функції, що працюють з будь-якими фігурами."""

from collections.abc import Iterable

from project.task_6_1.shape import Shape


def _as_shapes(shapes: Iterable[Shape]) -> list[Shape]:
    """Скопіювати фігури в список і перевірити, що всі вони Shape."""
    result = list(shapes)
    if not all(isinstance(shape, Shape) for shape in result):
        raise TypeError("Усі елементи мають бути фігурами")
    return result


def total_area(shapes: Iterable[Shape]) -> float:
    """Сумарна площа; для порожнього набору дорівнює 0."""
    return sum((shape.area() for shape in _as_shapes(shapes)), 0.0)


def largest(shapes: Iterable[Shape]) -> Shape:
    """Фігура з найбільшою площею."""
    items = _as_shapes(shapes)
    if not items:
        raise ValueError("Список фігур порожній")
    return max(items, key=lambda shape: shape.area())


def sort_by_area(shapes: Iterable[Shape], reverse: bool = False) -> list[Shape]:
    """Новий список фігур, відсортований за площею."""
    return sorted(_as_shapes(shapes), key=lambda shape: shape.area(), reverse=reverse)
