"""Тести задачі 5.6."""

import pytest

from project.task_5_6.person import Person
from project.task_5_6.search import find_students
from project.task_5_6.student import Student
from project.task_5_6.teacher import Teacher


def test_info_extends_base() -> None:
    """info() нащадків містить базову інформацію."""
    assert Student("Коваль", 19, "КН-21").info() == "Коваль, вік: 19, група: КН-21"
    assert Teacher("Бойко", 40, "ПЗ").info() == "Бойко, вік: 40, кафедра: ПЗ"


def test_find_students() -> None:
    """Повертаються лише студенти."""
    student = Student("A", 18, "G")
    people = [Person("P", 30), student, Teacher("T", 50, "D")]
    assert find_students(people) == [student]
    assert isinstance(student, Person)
    assert find_students([]) == []


def test_age_boundaries() -> None:
    """Вік 0 та 130 допустимі, за межами - ні."""
    assert Person("A", 0).age == 0
    assert Person("B", 130).age == 130
    for age in (-1, 131):
        with pytest.raises(ValueError):
            Person("C", age)


def test_invalid_data() -> None:
    """Некоректні типи та порожні рядки відхиляються."""
    with pytest.raises(TypeError):
        Person("A", 18.5)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        Student("A", 18, " ")
    with pytest.raises(TypeError):
        find_students([1])  # type: ignore[list-item]
