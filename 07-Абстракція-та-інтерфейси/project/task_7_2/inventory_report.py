"""Звіт про залишки на складі."""

from project.task_7_2.report import Report


class InventoryReport(Report):
    """Звіт «товар → кількість» зі стандартним підвалом."""

    def __init__(self, stock: dict[str, int], title: str = "Склад") -> None:
        """Створити звіт; кількості мають бути невід'ємними цілими."""
        super().__init__(title)
        if not isinstance(stock, dict):
            raise TypeError("Залишки мають бути словником")
        for product, quantity in stock.items():
            if not isinstance(product, str):
                raise TypeError("Назва товару має бути рядком")
            if isinstance(quantity, bool) or not isinstance(quantity, int):
                raise TypeError("Кількість має бути цілим числом")
            if not product.strip() or quantity < 0:
                raise ValueError("Некоректний товар або кількість")
        self._stock = dict(stock)

    def _rows(self) -> list[str]:
        """Повернути по рядку на кожен товар."""
        return [f"{name}: {qty} шт." for name, qty in self._stock.items()]
