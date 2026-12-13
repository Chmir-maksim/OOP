"""Статистика."""

from collections.abc import Iterable

from project.validation import require_number


class ReportData:
    """Лише рахує статистику."""

    def __init__(self, values: Iterable[float]) -> None:
        """Копіює та перевіряє числа."""
        self.values: tuple[float, ...] = tuple(require_number(v, "value") for v in values)

    @property
    def total(self) -> float:
        """Сума значень (0 для порожнього набору)."""
        return sum(self.values)

    @property
    def average(self) -> float:
        """Середнє значення (0.0 для порожнього набору)."""
        return self.total / len(self.values) if self.values else 0.0
