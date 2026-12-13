"""Тести для Inventory."""
import pytest

from project.inventory import Inventory


def test_add_remove_quantity():
    """Звичайний випадок."""
    inv = Inventory()
    inv.add("яблука", 10)
    inv.add("яблука", 5)
    inv.remove("яблука", 3)
    assert inv.quantity("яблука") == 12
    assert inv.quantity("груші") == 0


def test_remove_exactly_all():
    """Межа: прибрати рівно все."""
    inv = Inventory()
    inv.add("a", 2)
    inv.remove("a", 2)
    assert inv.quantity("a") == 0
    assert inv.items() == {}


def test_invalid():
    """Забагато, нуль і порожня назва — ValueError."""
    inv = Inventory()
    inv.add("a", 2)
    with pytest.raises(ValueError):
        inv.remove("a", 3)
    with pytest.raises(ValueError):
        inv.add("a", 0)
    with pytest.raises(ValueError):
        inv.add("", 1)


def test_items_is_copy():
    """items() повертає копію."""
    inv = Inventory()
    inv.add("a", 1)
    inv.items()["a"] = 999
    assert inv.quantity("a") == 1
