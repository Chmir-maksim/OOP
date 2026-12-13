"""Базовий персонаж."""

from abc import ABC, abstractmethod


def check_int(value: int, label: str, minimum: int) -> int:
    """Перевірити, що значення є цілим числом не меншим за minimum."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{label}: очікується ціле число")
    if value < minimum:
        raise ValueError(f"{label}: значення має бути не меншим за {minimum}")
    return value


class Character(ABC):
    """Персонаж з ім'ям і силою удару."""

    def __init__(self, name: str, damage: int) -> None:
        """Зберегти ім'я та додатну шкоду."""
        if not isinstance(name, str):
            raise TypeError("Ім'я має бути рядком")
        if not name.strip():
            raise ValueError("Ім'я не може бути порожнім")
        self.name: str = name.strip()
        self.damage: int = check_int(damage, "Шкода", 1)

    @abstractmethod
    def attack(self) -> int:
        """Атакувати та повернути завдану шкоду."""
