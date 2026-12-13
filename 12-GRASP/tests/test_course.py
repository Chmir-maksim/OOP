"""Тести задачі 12.2."""

import pytest

from project.task_12_2.course import Course
from project.task_12_2.enrollment import Enrollment


def test_enroll_creates_enrollment() -> None:
    """enroll створює запис, students повертає кортеж."""
    course = Course("ООП", 2)
    assert course.enroll("Оля") == Enrollment("Оля", "ООП")
    assert course.students() == ("Оля",)
    assert isinstance(course.students(), tuple)


def test_duplicate_is_rejected() -> None:
    """Дублікат -> ValueError без зміни списку."""
    course = Course("ООП", 3)
    course.enroll("Оля")
    with pytest.raises(ValueError):
        course.enroll("Оля")
    assert course.students() == ("Оля",)


def test_overflow_is_rejected() -> None:
    """Переповнення -> ValueError."""
    course = Course("ООП", 1)
    course.enroll("Оля")
    with pytest.raises(ValueError):
        course.enroll("Іван")
    assert course.students() == ("Оля",)


def test_invalid_data() -> None:
    """Нульова місткість та порожнє ім'я."""
    with pytest.raises(ValueError):
        Course("ООП", 0)
    with pytest.raises(ValueError):
        Course("ООП", 1).enroll("  ")
