"""Розширення: працівник (жоден наявний клас не змінено)."""

from project.task_11_5.discount import Discount


class EmployeeDiscount(Discount):
    """Знижка працівника."""

    @property
    def rate(self) -> float:
        """30 %."""
        return 0.30
