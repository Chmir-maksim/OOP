"""Тести задачі 10.1."""

from dataclasses import asdict, replace

import pytest

from project.task_10_1.point import Point
from project.task_10_1.student import Student


def test_eq_repr_and_sorting() -> None:
    """Автоматичні __eq__, __repr__ та порівняння."""
    assert Point(1, 2) == Point(1, 2)
    assert repr(Point(1, 2)) == "Point(x=1, y=2)"
    points = [Point(2, 1), Point(1, 5), Point(1, 2)]
    assert sorted(points) == [Point(1, 2), Point(1, 5), Point(2, 1)]


def test_asdict_and_replace() -> None:
    """asdict дає глибоку копію, replace - новий об'єкт."""
    student = Student("Оля", grades=[90])
    data = asdict(student)
    assert data == {"name": "Оля", "group": "КН-21", "grades": [90]}
    data["grades"].append(1)
    assert student.grades == [90]
    other = replace(student, group="КН-22")
    assert (other.group, student.group) == ("КН-22", "КН-21")


def test_default_grades_not_shared() -> None:
    """Граничний випадок: порожні списки оцінок незалежні."""
    first, second = Student("А"), Student("Б")
    first.grades.append(100)
    assert second.grades == []


@pytest.mark.parametrize(
    "factory, error",
    [
        (lambda: Point("1", 2), TypeError),
        (lambda: Point(float("nan"), 0), ValueError),
        (lambda: Student(""), ValueError),
        (lambda: Student("А", grades=[101]), ValueError),
        (lambda: replace(Student("А"), grades=[-1]), ValueError),
    ],
)
def test_invalid_data(factory, error: type[Exception]) -> None:
    """Некоректні дані відхиляються."""
    with pytest.raises(error):
        factory()
