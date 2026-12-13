"""Абстрактна фігура."""

from abc import ABC, abstractmethod


class Shape(ABC):
    """Незмінна фігура; спільний контракт — лише площа."""

    @abstractmethod
    def area(self) -> float:
        """Площа фігури."""
