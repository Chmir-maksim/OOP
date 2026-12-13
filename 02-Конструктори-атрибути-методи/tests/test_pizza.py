import pytest

from project.pizza import Pizza


def test_default_and_price():
    p = Pizza()
    assert p.size == 30 and p.toppings == []
    assert p.price() == 130
    assert p.add("сир").add("гриби").price() == 150


def test_toppings_not_shared():
    a, b = Pizza(), Pizza()
    a.add("сир")
    assert b.toppings == [] and a.toppings == ["сир"]


def test_passed_list_is_copied():
    src = ["сир"]
    p = Pizza(30, src)
    src.append("шинка")
    assert p.toppings == ["сир"]


def test_invalid():
    with pytest.raises(ValueError):
        Pizza(size=10)
    with pytest.raises(ValueError):
        Pizza().add("")
    with pytest.raises(ValueError):
        Pizza(30, [5])
