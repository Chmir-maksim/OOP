import pytest

from project.temperature import Temperature


def test_conversions():
    assert Temperature.from_fahrenheit(212).celsius == pytest.approx(100)
    assert Temperature.from_kelvin(273.15).celsius == pytest.approx(0)
    assert Temperature(100).to_fahrenheit() == pytest.approx(212)


def test_boundary_absolute_zero():
    assert Temperature.is_valid(-273.15)
    assert not Temperature.is_valid(-273.16)
    assert Temperature.from_kelvin(0).celsius == pytest.approx(-273.15)


def test_invalid():
    with pytest.raises(ValueError):
        Temperature(-300)
    with pytest.raises(ValueError):
        Temperature.from_kelvin(-1)
    with pytest.raises(TypeError):
        Temperature.from_fahrenheit("100")
    assert not Temperature.is_valid("20")
