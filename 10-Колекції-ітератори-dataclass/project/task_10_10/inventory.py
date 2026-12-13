"""Склад товарів на основі MutableMapping."""

from collections.abc import Iterator, Mapping, MutableMapping


class Inventory(MutableMapping[str, int]):
    """Відображення sku -> кількість.

    Достатньо реалізувати п'ять методів: get, pop, update, items, ==
    та інші успадковуються з MutableMapping. update проходить через
    __setitem__, тож перевіряється кожне значення, але пари, записані
    до помилкової, залишаються.
    """

    def __init__(self, initial: Mapping[str, int] | None = None) -> None:
        """Створити склад, за бажанням із початковими залишками."""
        self._stock: dict[str, int] = {}
        if initial is not None:
            self.update(initial)

    def __getitem__(self, sku: str) -> int:
        """Кількість товару; KeyError, якщо його немає."""
        return self._stock[sku]

    def __setitem__(self, sku: str, quantity: int) -> None:
        """Записати кількість - невід'ємне ціле число."""
        if not isinstance(sku, str) or not sku.strip():
            raise TypeError("sku має бути непорожнім рядком")
        if isinstance(quantity, bool) or not isinstance(quantity, int):
            raise TypeError("Кількість має бути цілим числом")
        if quantity < 0:
            raise ValueError("Кількість не може бути від'ємною")
        self._stock[sku] = quantity

    def __delitem__(self, sku: str) -> None:
        """Видалити товар."""
        del self._stock[sku]

    def __iter__(self) -> Iterator[str]:
        """Обхід артикулів."""
        return iter(self._stock)

    def __len__(self) -> int:
        """Кількість різних товарів."""
        return len(self._stock)

    def __repr__(self) -> str:
        """Подання складу."""
        return f"Inventory({self._stock!r})"

    def total(self) -> int:
        """Загальна кількість одиниць усіх товарів."""
        return sum(self._stock.values())
