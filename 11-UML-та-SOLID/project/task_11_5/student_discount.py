"""Студент."""

from project.task_11_5.discount import Discount


class StudentDiscount(Discount):
    """Студентська знижка."""

    @property
    def rate(self) -> float:
        """10 %."""
        return 0.10
