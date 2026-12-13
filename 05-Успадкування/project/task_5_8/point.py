"""Точка на площині."""

from project.task_5_8.eq_mixin import EqMixin
from project.task_5_8.repr_mixin import ReprMixin


class Point(ReprMixin, EqMixin):
    """Точка з координатами x та y."""

    def __init__(self, x: float, y: float) -> None:
        """Перевірити та зберегти координати."""
        super().__init__()
        for value in (x, y):
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeError("Координати мають бути числами")
            if not float("-inf") < value < float("inf"):
                raise ValueError("Координати мають бути скінченними")
        self.x: float = x
        self.y: float = y
