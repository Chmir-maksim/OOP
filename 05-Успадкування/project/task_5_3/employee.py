"""Базовий працівник."""


def require_amount(value: float, label: str) -> float:
    """Перевірити, що value є скінченною невід'ємною сумою."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{label}: очікується число")
    if not 0 <= value < float("inf"):
        raise ValueError(f"{label}: значення має бути скінченним і невід'ємним")
    return float(value)


class Employee:
    """Працівник з ім'ям та ставкою."""

    def __init__(self, name: str, rate: float) -> None:
        """Зберегти ім'я та ставку."""
        if not isinstance(name, str):
            raise TypeError("Ім'я має бути рядком")
        if not name.strip():
            raise ValueError("Ім'я не може бути порожнім")
        self.name: str = name.strip()
        self.rate: float = require_amount(rate, "Ставка")

    def pay(self) -> float:
        """Повернути виплату: саму ставку."""
        return self.rate
