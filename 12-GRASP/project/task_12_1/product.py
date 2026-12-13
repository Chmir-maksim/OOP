"""Товар (задача 12.1)."""


class Product:
    """Товар із назвою та ціною.

    GRASP: Information Expert. Ціну знає лише товар, тому саме він рахує
    вартість заданої кількості й не віддає ціну назовні для обчислень.
    """

    def __init__(self, name: str, price: float) -> None:
        """Створити товар; порожня назва чи від'ємна ціна -> ValueError."""
        if not name.strip():
            raise ValueError("Назва товару не може бути порожньою")
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")
        self._name = name
        self._price = price

    def cost_for(self, qty: int) -> float:
        """Повернути вартість `qty` одиниць товару."""
        return self._price * qty
