"""Статистика (задача 12.5)."""

from collections.abc import Sequence


class Stats:
    """Обчислює статистичні показники числової послідовності.

    GRASP: High Cohesion. Усі методи працюють лише з числовими вибірками.
    """

    @staticmethod
    def mean(values: Sequence[float]) -> float:
        """Повернути середнє; порожня послідовність -> ValueError."""
        if not values:
            raise ValueError("Порожня послідовність")
        return sum(values) / len(values)

    @staticmethod
    def median(values: Sequence[float]) -> float:
        """Повернути медіану; порожня послідовність -> ValueError."""
        if not values:
            raise ValueError("Порожня послідовність")
        ordered = sorted(values)
        middle = len(ordered) // 2
        if len(ordered) % 2:
            return ordered[middle]
        return (ordered[middle - 1] + ordered[middle]) / 2
