"""Тести для Temperature."""
import pytest

from project.temperature import Temperature


def test_fahrenheit_read():
    """Звичайний випадок: перерахунок °C → °F."""
    assert Temperature(100).fahrenheit == 212


def test_fahrenheit_write():
    """Запис через °F змінює °C."""
    t = Temperature()
    t.fahrenheit = 32
    assert t.celsius == 0


def test_absolute_zero_boundary():
    """Межа: -273.15 дозволено."""
    assert Temperature(-273.15).celsius == -273.15


def test_below_absolute_zero():
    """Нижче абсолютного нуля — ValueError."""
    with pytest.raises(ValueError):
        Temperature(-273.16)
    t = Temperature()
    with pytest.raises(ValueError):
        t.fahrenheit = -500
