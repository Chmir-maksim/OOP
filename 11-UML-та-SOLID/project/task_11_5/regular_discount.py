"""Звичайний клієнт."""

from project.task_11_5.discount import Discount


class RegularDiscount(Discount):
    """Без знижки."""

    @property
    def rate(self) -> float:
        """0 %."""
        return 0.0
