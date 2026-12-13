"""Квадрат."""

from project.task_5_4.rectangle import Rectangle


class Square(Rectangle):
    """Прямокутник з однаковими сторонами."""

    def __init__(self, side: float) -> None:
        """Викликати конструктор Rectangle з однаковими сторонами."""
        super().__init__(side, side)

    @property
    def side(self) -> float:
        """Сторона квадрата."""
        return self.width
