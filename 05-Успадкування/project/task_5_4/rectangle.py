"""Прямокутник."""

from project.task_5_4.shape import Shape


class Rectangle(Shape):
    """Прямокутник з додатними сторонами (незмінюваний)."""

    def __init__(self, width: float, height: float) -> None:
        """Перевірити та зберегти сторони."""
        super().__init__()
        self._width: float = self._check_side(width)
        self._height: float = self._check_side(height)

    @staticmethod
    def _check_side(value: float) -> float:
        """Перевірити, що сторона є скінченним додатним числом."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("Сторона має бути числом")
        if not 0 < value < float("inf"):
            raise ValueError("Сторона має бути скінченним додатним числом")
        return float(value)

    @property
    def width(self) -> float:
        """Ширина."""
        return self._width

    @property
    def height(self) -> float:
        """Висота."""
        return self._height

    def area(self) -> float:
        """Повернути добуток сторін."""
        return self.width * self.height

    def describe(self) -> str:
        """Розширити базовий опис сторонами."""
        return f"{super().describe()}, сторони {self.width:g} x {self.height:g}"
