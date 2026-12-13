"""Кешоване джерело курсів (задача 12.9)."""

from project.task_12_9.rate_provider import RateProvider


class CachedRates(RateProvider):
    """Обгортка, що кешує курси та рахує звернення до джерела.

    GRASP: Protected Variations. Кешування додається за тим самим інтерфейсом,
    тому клієнтський код не змінюється.
    """

    def __init__(self, source: RateProvider) -> None:
        """Обгорнути інше джерело курсів."""
        self._source = source
        self._cache: dict[tuple[str, str], float] = {}
        self._source_calls = 0

    @property
    def source_calls(self) -> int:
        """Кількість звернень до джерела."""
        return self._source_calls

    def rate(self, source: str, target: str) -> float:
        """Повернути курс із кешу або отримати його з джерела."""
        pair = (source, target)
        if pair not in self._cache:
            self._source_calls += 1
            self._cache[pair] = self._source.rate(source, target)
        return self._cache[pair]
