"""Кошик покупок.

Запис `items: list = []` у dataclass заборонений: значення за замовчуванням
створюється один раз і було б спільним для всіх об'єктів, тому dataclass
піднімає ValueError ще під час оголошення класу. Замість нього
використовується field(default_factory=list): новий список для кожного кошика.
"""

from dataclasses import dataclass, field

from project.task_10_3.cart_item import CartItem


@dataclass
class Cart:
    """Кошик зі списком позицій."""

    items: list[CartItem] = field(default_factory=list)

    def __post_init__(self) -> None:
        """Перевірити початковий список позицій."""
        if not isinstance(self.items, list) or not all(
            isinstance(item, CartItem) for item in self.items
        ):
            raise TypeError("items має бути списком CartItem")

    def add(self, name: str, price: float, qty: int = 1) -> None:
        """Додати позицію до кошика."""
        self.items.append(CartItem(name, price, qty))

    def total(self) -> float:
        """Загальна вартість, заокруглена до копійок."""
        return round(sum(item.subtotal for item in self.items), 2)
