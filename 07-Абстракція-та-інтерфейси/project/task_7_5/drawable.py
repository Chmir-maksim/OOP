"""Структурний інтерфейс для всього, що можна намалювати."""

from typing import Protocol, runtime_checkable


@runtime_checkable
class Drawable(Protocol):
    """Протокол: достатньо мати метод draw(), наслідування не потрібне."""

    def draw(self) -> str:
        """Повернути зображення об'єкта."""
        ...
