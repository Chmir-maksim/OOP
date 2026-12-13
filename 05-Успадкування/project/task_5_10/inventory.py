"""Інвентар гравця."""

from typing import TypeVar

from project.task_5_10.item import Item
from project.task_5_10.weapon import Weapon

ItemT = TypeVar("ItemT", bound=Item)


class Inventory:
    """Колекція ігрових предметів."""

    def __init__(self) -> None:
        """Створити порожній інвентар."""
        self._items: list[Item] = []

    def add(self, item: Item) -> None:
        """Додати предмет."""
        if not isinstance(item, Item):
            raise TypeError("Додати можна лише Item")
        self._items.append(item)

    def total_weight(self) -> float:
        """Повернути сумарну вагу."""
        return sum((item.weight for item in self._items), 0.0)

    def of_type(self, cls: type[ItemT]) -> list[ItemT]:
        """Повернути предмети класу cls та його нащадків."""
        if not (isinstance(cls, type) and issubclass(cls, Item)):
            raise TypeError("cls має бути Item або його нащадком")
        return [item for item in self._items if isinstance(item, cls)]

    def strongest_weapon(self) -> Weapon | None:
        """Повернути зброю з найбільшою шкодою або None."""
        return max(self.of_type(Weapon), key=lambda w: w.damage, default=None)
