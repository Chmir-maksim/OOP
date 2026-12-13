"""Тести для Student."""
import pytest

from project.student import Student


def test_add_grade_and_tuple():
    """grades — кортеж із доданими оцінками."""
    s = Student(1, "Оля")
    s.add_grade(90)
    s.add_grade(0)
    assert s.grades == (90, 0)
    assert isinstance(s.grades, tuple)


def test_immutable_id_and_grades():
    """id та grades не можна змінити ззовні."""
    s = Student(1, "Оля")
    with pytest.raises(AttributeError):
        s.id = 2
    with pytest.raises(AttributeError):
        s.grades = (1,)
    with pytest.raises(AttributeError):
        s.grades.append(5)


def test_invalid_values():
    """Некоректні ім'я та оцінка — ValueError."""
    with pytest.raises(ValueError):
        Student(1, "  ")
    s = Student(1, "Оля")
    with pytest.raises(ValueError):
        s.add_grade(101)
    with pytest.raises(ValueError):
        s.name = ""
