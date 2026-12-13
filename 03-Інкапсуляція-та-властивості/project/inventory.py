"""Задача 3.7: склад."""
from __future__ import annotations


class Inventory:
    """Склад: приховане відображення «товар → кількість»."""

    def __init__(self) -> None:
        """Створює порожній склад."""
        self._stock: dict[str, int] = {}

    @staticmethod
    def _check(name: str, qty: int) -> None:
        """Перевіряє назву (непорожня) та кількість (додатне ціле)."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва товару не може бути порожньою")
        if isinstance(qty, bool) or not isinstance(qty, int) or qty <= 0:
            raise ValueError("Кількість має бути додатним цілим числом")

    def add(self, name: str, qty: int) -> None:
        """Додає qty одиниць товару."""
        self._check(name, qty)
        self._stock[name] = self._stock.get(name, 0) + qty

    def remove(self, name: str, qty: int) -> None:
        """Прибирає qty одиниць; не більше, ніж є на складі."""
        self._check(name, qty)
        available = self._stock.get(name, 0)
        if qty > available:
            raise ValueError("Недостатньо товару на складі")
        if qty == available:
            del self._stock[name]
        else:
            self._stock[name] = available - qty

    def quantity(self, name: str) -> int:
        """Повертає кількість товару (0, якщо його немає)."""
        return self._stock.get(name, 0)

    def items(self) -> dict[str, int]:
        """Повертає копію словника залишків."""
        return dict(self._stock)
