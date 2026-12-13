import pytest

from project.money import Money


def test_constructors_and_str():
    assert str(Money(1250)) == "12.50 грн"
    assert Money.from_float(12.5) == Money(1250)
    assert Money.from_string("12.50") == Money(1250)
    assert Money(1250).to_float() == 12.5


def test_boundaries_and_rounding():
    assert str(Money(0)) == "0.00 грн"
    assert str(Money(5)) == "0.05 грн"
    assert Money.from_float(0.1 + 0.2) == Money(30)
    assert Money.from_string("0.005") == Money(1)


def test_invalid():
    with pytest.raises(ValueError):
        Money(-1)
    with pytest.raises(TypeError):
        Money(1.5)
    with pytest.raises(ValueError):
        Money.from_string("abc")
    with pytest.raises(ValueError):
        Money.from_float(float("nan"))
    with pytest.raises(TypeError):
        Money.from_float("1")
