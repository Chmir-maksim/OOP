"""Фіксовані курси (задача 12.9)."""

from collections.abc import Mapping

from project.task_12_9.rate_provider import RateProvider


class FixedRates(RateProvider):
    """Курси з наперед заданої таблиці.

    GRASP: Protected Variations. Одна з реалізацій стабільного інтерфейсу.
    """

    def __init__(self, rates: Mapping[tuple[str, str], float]) -> None:
        """Зберегти копію таблиці; недодатний курс -> ValueError."""
        if any(value <= 0 for value in rates.values()):
            raise ValueError("Курс має бути додатним")
        self._rates = dict(rates)

    def rate(self, source: str, target: str) -> float:
        """Повернути курс із таблиці (1.0 для тієї самої валюти)."""
        if source == target:
            return 1.0
        try:
            return self._rates[source, target]
        except KeyError:
            raise ValueError(f"Невідомий курс {source} -> {target}") from None
