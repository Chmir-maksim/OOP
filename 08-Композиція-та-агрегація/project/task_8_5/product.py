"""Товар."""

from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class Product:
    """Незмінний товар (зв'язок з OrderLine: агрегація).

    Однаковими вважаються товари з однаковими назвою та ціною.
    """

    name: str
    price: float

    def __post_init__(self) -> None:
        """Перевірити назву та ціну."""
        if not isinstance(self.name, str):
            raise TypeError("Назва має бути рядком")
        if not self.name.strip():
            raise ValueError("Назва не може бути порожньою")
        if isinstance(self.price, bool) or not isinstance(self.price, (int, float)):
            raise TypeError("Ціна має бути числом")
        if not isfinite(self.price) or self.price < 0:
            raise ValueError("Ціна має бути невід'ємною")
