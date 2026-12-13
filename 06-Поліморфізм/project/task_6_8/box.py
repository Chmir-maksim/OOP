"""Власний клас із __lt__ для перевірки largest()."""

from functools import total_ordering
from numbers import Real


@total_ordering
class Box:
    """Коробка, що порівнюється за об'ємом."""

    def __init__(self, volume: float) -> None:
        """Зберегти невід'ємний об'єм."""
        if isinstance(volume, bool) or not isinstance(volume, Real):
            raise TypeError("Об'єм має бути числом")
        if not volume >= 0:
            raise ValueError("Об'єм не може бути від'ємним чи NaN")
        self.volume: float = volume

    def __eq__(self, other: object) -> bool:
        """Рівність за об'ємом."""
        if not isinstance(other, Box):
            return NotImplemented
        return self.volume == other.volume

    def __lt__(self, other: object) -> bool:
        """Порівняння за об'ємом."""
        if not isinstance(other, Box):
            return NotImplemented
        return self.volume < other.volume

    def __repr__(self) -> str:
        """Представлення для налагодження."""
        return f"Box({self.volume})"
