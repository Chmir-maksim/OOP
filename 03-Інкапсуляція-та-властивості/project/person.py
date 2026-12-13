"""Задача 3.3: людина."""
from __future__ import annotations


class Person:
    """Людина з валідованими іменем і віком."""

    def __init__(self, name: str, age: int) -> None:
        """Створює людину; значення проходять валідацію сеттерів."""
        self._name: str = ""
        self._age: int = 0
        self.name = name
        self.age = age

    @property
    def name(self) -> str:
        """Ім'я (непорожнє, без пробілів по краях)."""
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        """Встановлює ім'я; обрізає пробіли, порожнє відхиляє."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Ім'я не може бути порожнім")
        self._name = value.strip()

    @property
    def age(self) -> int:
        """Вік у діапазоні 0..150."""
        return self._age

    @age.setter
    def age(self, value: int) -> None:
        """Встановлює вік; допустимі цілі значення 0..150."""
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError("Вік має бути цілим числом")
        if not 0 <= value <= 150:
            raise ValueError("Вік має бути в межах 0..150")
        self._age = value

    @property
    def is_adult(self) -> bool:
        """Чи досяг людина 18 років (лише читання)."""
        return self._age >= 18
