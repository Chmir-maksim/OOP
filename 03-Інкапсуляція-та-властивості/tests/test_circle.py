"""Тести для Circle."""
import math

import pytest

from project.circle import Circle


def test_area():
    """Звичайний випадок: площа за формулою."""
    assert Circle(2).area == pytest.approx(math.pi * 4)


def test_cache():
    """Повторне читання площі не перераховує її."""
    c = Circle(1)
    assert c.compute_count == 0
    c.area
    c.area
    assert c.compute_count == 1


def test_recompute_after_radius_change():
    """Після зміни радіуса площа перераховується."""
    c = Circle(1)
    c.area
    c.radius = 3
    assert c.area == pytest.approx(math.pi * 9)
    assert c.compute_count == 2


def test_invalid_radius():
    """Нуль і від'ємний радіус — ValueError."""
    with pytest.raises(ValueError):
        Circle(0)
    c = Circle(1)
    with pytest.raises(ValueError):
        c.radius = -1
