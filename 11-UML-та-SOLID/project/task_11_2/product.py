"""Товар."""

from project.validation import require_number, require_text


class Product:
    """Товар із назвою та захищеною ціною."""

    def __init__(self, name: str, price: float) -> None:
        """Створює товар."""
        self.name = require_text(name, "name")
        self._price = require_number(price, "price", 0)

    @property
    def price(self) -> float:
        """Ціна товару."""
        return self._price
