"""Базовий ігровий предмет."""


def require_non_negative(value: float, label: str) -> float:
    """Перевірити, що value є скінченним невід'ємним числом."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{label}: очікується число")
    if not 0 <= value < float("inf"):
        raise ValueError(f"{label}: значення має бути скінченним і невід'ємним")
    return float(value)


class Item:
    """Предмет з назвою та вагою."""

    def __init__(self, name: str, weight: float) -> None:
        """Зберегти назву та вагу."""
        if not isinstance(name, str):
            raise TypeError("Назва має бути рядком")
        if not name.strip():
            raise ValueError("Назва не може бути порожньою")
        self.name: str = name.strip()
        self.weight: float = require_non_negative(weight, "Вага")

    def describe(self) -> str:
        """Повернути назву та вагу."""
        return f"{self.name} (вага {self.weight:g})"
