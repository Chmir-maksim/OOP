"""Позиція кошика."""

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class CartItem:
    """Товар у кошику: назва, ціна за одиницю та кількість."""

    name: str
    price: float
    qty: int

    def __post_init__(self) -> None:
        """Перевірити назву, ціну та кількість."""
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Назва має бути непорожнім рядком")
        if isinstance(self.price, bool) or not isinstance(self.price, (int, float)):
            raise TypeError("Ціна має бути числом")
        if not math.isfinite(self.price) or self.price < 0:
            raise ValueError("Ціна має бути скінченною та невід'ємною")
        if isinstance(self.qty, bool) or not isinstance(self.qty, int):
            raise TypeError("Кількість має бути цілим числом")
        if self.qty <= 0:
            raise ValueError("Кількість має бути додатною")

    @property
    def subtotal(self) -> float:
        """Вартість позиції."""
        return self.price * self.qty
