"""Базовий клас людини."""


def require_text(value: str, label: str) -> str:
    """Перевірити, що value є непорожнім рядком."""
    if not isinstance(value, str):
        raise TypeError(f"{label}: очікується рядок")
    if not value.strip():
        raise ValueError(f"{label}: рядок не може бути порожнім")
    return value.strip()


class Person:
    """Людина з прізвищем та віком."""

    def __init__(self, surname: str, age: int) -> None:
        """Зберегти прізвище та вік від 0 до 130."""
        self.surname: str = require_text(surname, "Прізвище")
        if isinstance(age, bool) or not isinstance(age, int):
            raise TypeError("Вік має бути цілим числом")
        if not 0 <= age <= 130:
            raise ValueError("Вік має бути в межах 0..130")
        self.age: int = age

    def info(self) -> str:
        """Повернути прізвище та вік."""
        return f"{self.surname}, вік: {self.age}"
