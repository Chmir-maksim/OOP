"""Тести для Person."""
import pytest

from project.person import Person


def test_name_stripped():
    """Пробіли по краях імені відкидаються."""
    assert Person("  Оля  ", 20).name == "Оля"


def test_age_boundaries_and_adult():
    """Межі віку та is_adult."""
    assert Person("A", 0).age == 0
    assert Person("A", 150).age == 150
    assert not Person("A", 17).is_adult
    assert Person("A", 18).is_adult


def test_invalid_values():
    """Некоректні ім'я та вік дають ValueError."""
    with pytest.raises(ValueError):
        Person("   ", 10)
    with pytest.raises(ValueError):
        Person("A", -1)
    with pytest.raises(ValueError):
        Person("A", 151)


def test_is_adult_read_only():
    """is_adult лише для читання."""
    with pytest.raises(AttributeError):
        Person("A", 20).is_adult = False
