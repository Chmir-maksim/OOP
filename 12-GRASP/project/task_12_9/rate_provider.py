"""Інтерфейс джерела курсів (задача 12.9)."""

from abc import ABC, abstractmethod


class RateProvider(ABC):
    """Джерело курсів валют.

    GRASP: Protected Variations. Стабільний інтерфейс захищає Money від змін
    у способі отримання курсів.
    """

    @abstractmethod
    def rate(self, source: str, target: str) -> float:
        """Повернути курс `source` -> `target`; невідома пара -> ValueError."""
