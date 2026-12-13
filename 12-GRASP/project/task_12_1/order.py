"""Замовлення (задача 12.1)."""

from project.task_12_1.order_line import OrderLine


class Order:
    """Замовлення з відсотковою знижкою.

    GRASP: Information Expert. Замовлення володіє рядками та знижкою, тому
    саме воно рахує підсумок без зовнішнього «калькулятора».
    """

    def __init__(self, discount_pct: float = 0) -> None:
        """Створити замовлення; знижка поза межами 0..100 -> ValueError."""
        if not 0 <= discount_pct <= 100:
            raise ValueError("Знижка має бути в межах від 0 до 100")
        self._discount_pct = discount_pct
        self._lines: list[OrderLine] = []

    def add_line(self, line: OrderLine) -> None:
        """Додати рядок до замовлення."""
        self._lines.append(line)

    def total(self) -> float:
        """Повернути суму замовлення зі знижкою (2 знаки після коми)."""
        gross = sum(line.subtotal() for line in self._lines)
        return round(gross * (100 - self._discount_pct) / 100, 2)
