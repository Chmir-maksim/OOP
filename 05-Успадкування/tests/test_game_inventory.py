"""Тести задачі 5.10."""

import pytest

from project.task_5_10.armor import Armor
from project.task_5_10.inventory import Inventory
from project.task_5_10.item import Item
from project.task_5_10.potion import Potion
from project.task_5_10.weapon import Weapon


def test_inventory() -> None:
    """Вага, фільтр за типом і найсильніша зброя."""
    sword, bow = Weapon("Меч", 5, 30), Weapon("Лук", 2, 18)
    bag = Inventory()
    for item in (sword, bow, Potion("Зілля", 0.5, 50), Armor("Щит", 7, 15)):
        bag.add(item)
    assert bag.total_weight() == pytest.approx(14.5)
    assert bag.of_type(Weapon) == [sword, bow]
    assert len(bag.of_type(Item)) == 4
    assert all(isinstance(item, Item) for item in bag.of_type(Item))
    assert bag.strongest_weapon() is sword


def test_empty_inventory() -> None:
    """Порожній інвентар."""
    bag = Inventory()
    assert bag.total_weight() == 0
    assert bag.of_type(Potion) == []
    assert bag.strongest_weapon() is None


def test_invalid_data() -> None:
    """Некоректні предмети та типи відхиляються."""
    with pytest.raises(TypeError):
        Inventory().add("меч")  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        Inventory().of_type(str)  # type: ignore[type-var]
    with pytest.raises(ValueError):
        Weapon("Меч", -1, 10)
    with pytest.raises(ValueError):
        Potion("", 1, 10)
    with pytest.raises(TypeError):
        Armor("Щит", 1, "15")  # type: ignore[arg-type]
