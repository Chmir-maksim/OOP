"""Дані для створення комплектуючої."""

from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class PartInfo:
    """Незмінний опис деталі (залежність: з нього Computer створює частини)."""

    name: str
    characteristic: str
    price: float

    def __post_init__(self) -> None:
        """Перевірити назву, характеристику та ціну."""
        for value in (self.name, self.characteristic):
            if not isinstance(value, str):
                raise TypeError("Назва та характеристика мають бути рядками")
            if not value.strip():
                raise ValueError("Назва та характеристика не можуть бути порожніми")
        if isinstance(self.price, bool) or not isinstance(self.price, (int, float)):
            raise TypeError("Ціна має бути числом")
        if not isfinite(self.price) or self.price < 0:
            raise ValueError("Ціна має бути невід'ємною")
