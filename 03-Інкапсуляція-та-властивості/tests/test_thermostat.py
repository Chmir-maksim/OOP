"""Тести для Thermostat."""
import pytest

from project.thermostat import Thermostat


def test_target_within_range():
    """Значення в діапазоні зберігається без змін."""
    t = Thermostat(10, 30, 22)
    assert t.target == 22


def test_clamp():
    """Значення поза діапазоном обмежується, а не кидає помилку."""
    t = Thermostat(10, 30)
    t.target = 100
    assert t.target == 30
    t.target = -5
    assert t.target == 10


def test_heating_needed():
    """heating_needed, зокрема на межі."""
    t = Thermostat(10, 30, 20)
    assert t.heating_needed(19)
    assert not t.heating_needed(20)
    assert not t.heating_needed(25)


def test_invalid_range():
    """min_t >= max_t — ValueError."""
    with pytest.raises(ValueError):
        Thermostat(30, 10)
