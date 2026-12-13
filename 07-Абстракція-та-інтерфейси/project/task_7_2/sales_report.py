"""Звіт про продажі."""

import math
from numbers import Real

from project.task_7_2.report import Report


class SalesReport(Report):
    """Звіт «товар → сума» з підсумком у підвалі."""

    def __init__(self, sales: dict[str, float], title: str = "Продажі") -> None:
        """Створити звіт; суми мають бути невід'ємними числами."""
        super().__init__(title)
        if not isinstance(sales, dict):
            raise TypeError("Продажі мають бути словником")
        for product, amount in sales.items():
            if not isinstance(product, str):
                raise TypeError("Назва товару має бути рядком")
            if isinstance(amount, bool) or not isinstance(amount, Real):
                raise TypeError("Сума має бути числом")
            if not product.strip() or not math.isfinite(amount) or amount < 0:
                raise ValueError("Некоректний товар або сума")
        self._sales = dict(sales)

    def _rows(self) -> list[str]:
        """Повернути по рядку на кожен товар."""
        return [f"{name}: {amount:.2f}" for name, amount in self._sales.items()]

    def _footer(self) -> str:
        """Повернути загальну суму продажів."""
        return f"Разом: {math.fsum(self._sales.values()):.2f}"
