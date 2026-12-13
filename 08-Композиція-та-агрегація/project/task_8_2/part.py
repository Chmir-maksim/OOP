"""Базова комплектуюча."""

from project.task_8_2.part_info import PartInfo


class Part:
    """Комплектуюча — частина Computer (зв'язок: композиція)."""

    def __init__(self, info: PartInfo) -> None:
        """Створити деталь за незмінним описом."""
        if not isinstance(info, PartInfo):
            raise TypeError("Очікується PartInfo")
        self._info = info

    @property
    def name(self) -> str:
        """Назва."""
        return self._info.name

    @property
    def characteristic(self) -> str:
        """Характеристика."""
        return self._info.characteristic

    @property
    def price(self) -> float:
        """Ціна."""
        return self._info.price

    def describe(self) -> str:
        """Рядок із типом, назвою, характеристикою та ціною."""
        return (
            f"{type(self).__name__}: {self.name}, "
            f"{self.characteristic}, {self.price:.2f} грн"
        )
