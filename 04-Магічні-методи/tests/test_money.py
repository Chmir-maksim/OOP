import pytest

from project.money import Money


def test_add_sub_mul():
    a, b = Money(1050), Money(250)
    assert a + b == Money(1300)
    assert a - b == Money(800)
    assert b * 3 == 3 * b == Money(750)
    assert Money(100) * 0.5 == Money(50)
    assert a == Money(1050)  # операнд не змінився


def test_sum_and_bool():
    assert sum([Money(100), Money(250), Money(50)]) == Money(400)
    assert sum([Money(100, "USD")]) == Money(100, "USD")
    assert sum([]) == 0  # порожній sum дає int 0
    assert not Money(0) and Money(1)


def test_comparison_and_str():
    assert Money(100) < Money(200) and Money(200) >= Money(200)
    assert sorted([Money(5), Money(1)]) == [Money(1), Money(5)]
    assert str(Money(1050)) == "10.50 UAH"
    assert str(Money(-5, "usd")) == "-0.05 USD"
    assert repr(Money(5)) == "Money(5, 'UAH')"
    assert hash(Money(5)) == hash(Money(5))


def test_currency_mismatch():
    with pytest.raises(ValueError):
        Money(1, "UAH") + Money(1, "USD")
    with pytest.raises(ValueError):
        Money(1, "UAH") - Money(1, "USD")
    with pytest.raises(ValueError):
        Money(1, "UAH") < Money(2, "USD")
    assert Money(1, "UAH") != Money(1, "USD")


def test_invalid():
    with pytest.raises(TypeError):
        Money(1.5)
    with pytest.raises(ValueError):
        Money(1, "UA")
    with pytest.raises(TypeError):
        Money(1, 5)


def test_incompatible_types():
    m = Money(100)
    assert m.__add__(5) is NotImplemented
    assert m.__mul__("x") is NotImplemented
    assert m.__radd__(5) is NotImplemented
    with pytest.raises(TypeError):
        m + 5
    with pytest.raises(TypeError):
        sum([m], 5)
