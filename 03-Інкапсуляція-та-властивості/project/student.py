"""Задача 3.8: студент."""
from __future__ import annotations


class Student:
    """Студент із незмінним id, іменем і оцінками."""

    def __init__(self, student_id: int, name: str) -> None:
        """Створює студента з id та ім'ям."""
        self._id: int = student_id
        self._name: str = ""
        self._grades: list[int] = []
        self.name = name

    @property
    def id(self) -> int:
        """Ідентифікатор (лише читання)."""
        return self._id

    @property
    def name(self) -> str:
        """Ім'я студента (непорожнє)."""
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        """Встановлює ім'я; порожнє відхиляється."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Ім'я не може бути порожнім")
        self._name = value.strip()

    @property
    def grades(self) -> tuple[int, ...]:
        """Оцінки у вигляді кортежу (змінити ззовні не можна)."""
        return tuple(self._grades)

    def add_grade(self, grade: int) -> None:
        """Додає оцінку (ціле число 0..100)."""
        if isinstance(grade, bool) or not isinstance(grade, int) or not 0 <= grade <= 100:
            raise ValueError("Оцінка має бути цілим числом 0..100")
        self._grades.append(grade)
