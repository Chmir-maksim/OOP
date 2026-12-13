"""Задача 1.5: студент."""
from typing import Optional


class Student:
    """Студент: прізвище та список оцінок (0..100)."""

    DEBT_LIMIT = 60

    def __init__(self, surname: str, grades: Optional[list[float]] = None) -> None:
        if not isinstance(surname, str) or not surname.strip():
            raise ValueError("surname не може бути порожнім")
        self.surname: str = surname
        self.grades: list[float] = []
        for g in grades or []:
            self.add_grade(g)

    def add_grade(self, g: float) -> None:
        """Додає оцінку (0..100)."""
        if isinstance(g, bool) or not isinstance(g, (int, float)):
            raise TypeError("оцінка має бути числом")
        if not 0 <= g <= 100:
            raise ValueError("оцінка має бути в межах 0..100")
        self.grades.append(g)

    def average(self) -> float:
        """Середня оцінка (0.0, якщо оцінок немає)."""
        return sum(self.grades) / len(self.grades) if self.grades else 0.0

    def best(self) -> Optional[float]:
        """Найкраща оцінка (None, якщо оцінок немає)."""
        return max(self.grades) if self.grades else None

    def has_debt(self) -> bool:
        """Чи є оцінка нижче 60."""
        return any(g < self.DEBT_LIMIT for g in self.grades)

    def __repr__(self) -> str:
        return f"Student({self.surname!r}, {self.grades})"
