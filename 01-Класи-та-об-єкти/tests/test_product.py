import pytest

from project.product import Product


def test_final_price_and_total():
    p = Product("A", 200, 25)
    assert p.final_price() == 150
    assert p.total(3) == 450


def test_discount_bounds():
    p = Product("A", 100)
    assert p.final_price() == 100
    p.set_discount(100)
    assert p.final_price() == 0
    p.set_discount(0)
    assert p.total(0) == 0


def test_invalid():
    p = Product("A", 100)
    with pytest.raises(ValueError):
        p.set_discount(101)
    with pytest.raises(ValueError):
        p.set_discount(-1)
    with pytest.raises(ValueError):
        p.total(-1)
    with pytest.raises(ValueError):
        Product("A", -5)
    with pytest.raises(ValueError):
        Product("", 5)


def test_independence():
    a, b = Product("A", 10), Product("B", 10)
    a.set_discount(50)
    assert b.discount == 0
