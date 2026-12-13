"""Вантажівка."""

from project.task_5_2.vehicle import Vehicle, require_non_negative


class Truck(Vehicle):
    """Вантажівка на 6 колесах з вантажопідйомністю."""

    def __init__(self, brand: str, speed: float, capacity: float) -> None:
        """Викликати конструктор Vehicle та зберегти вантажопідйомність (т)."""
        super().__init__(brand, speed)
        self.capacity: float = require_non_negative(capacity, "Вантажопідйомність")

    def wheels(self) -> int:
        """Повернути 6."""
        return 6

    def describe(self) -> str:
        """Розширити базовий опис вантажопідйомністю."""
        return f"Вантажівка {super().describe()}, вантажопідйомність: {self.capacity:g} т"
