"""Тести задачі 10.10."""

import pytest

from project.task_10_10.inventory import Inventory


def test_inherited_methods() -> None:
    """get, pop, update, items та == працюють без власного коду."""
    stock = Inventory({"a": 2})
    stock.update({"b": 3})
    assert stock.get("a") == 2 and stock.get("z", 0) == 0
    assert list(stock.items()) == [("a", 2), ("b", 3)]
    assert stock == {"a": 2, "b": 3}
    assert stock.pop("a") == 2
    assert stock == Inventory({"b": 3})


def test_total_and_zero() -> None:
    """Порожній склад і нульова кількість."""
    stock = Inventory()
    assert stock.total() == 0 and len(stock) == 0
    stock["a"] = 0
    stock["b"] = 5
    assert stock.total() == 5


@pytest.mark.parametrize(
    "quantity, error",
    [(-1, ValueError), (1.5, TypeError), ("1", TypeError), (True, TypeError)],
)
def test_invalid_quantity(quantity, error: type[Exception]) -> None:
    """Перевірка діє і для [], і для update та setdefault."""
    stock = Inventory()
    with pytest.raises(error):
        stock["a"] = quantity
    with pytest.raises(error):
        stock.update(a=quantity)
    with pytest.raises(error):
        stock.setdefault("a", quantity)
    assert len(stock) == 0


def test_missing_and_bad_key() -> None:
    """Відсутній або некоректний артикул."""
    stock = Inventory()
    with pytest.raises(KeyError):
        stock["x"]
    with pytest.raises(KeyError):
        stock.pop("x")
    with pytest.raises(TypeError):
        stock[1] = 1
