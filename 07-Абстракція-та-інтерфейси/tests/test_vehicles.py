"""Тести задачі 7.4."""

import pytest

from project.task_7_4.bicycle import Bicycle
from project.task_7_4.car import Car
from project.task_7_4.plane import Plane
from project.task_7_4.vehicle import Vehicle


@pytest.mark.parametrize("vehicle", [Car(100), Bicycle(100), Plane(100)])
def test_travel_time(vehicle: Vehicle) -> None:
    """Усі реалізації рахують час однаково."""
    assert vehicle.travel_time(250) == 2.5


def test_zero_distance_and_independence() -> None:
    """Нульова відстань та незалежні швидкості."""
    slow, fast = Car(50), Car(200)
    assert slow.travel_time(0) == 0
    assert (slow.max_speed, fast.max_speed) == (50, 200)


def test_invalid_data() -> None:
    """Некоректні швидкість і відстань."""
    with pytest.raises(ValueError):
        Plane(0)
    with pytest.raises(ValueError):
        Car().travel_time(-1)
    with pytest.raises(TypeError):
        Bicycle().travel_time("10")


def test_abstract() -> None:
    """Vehicle не створюється напряму, max_speed лише для читання."""
    with pytest.raises(TypeError):
        Vehicle()
    with pytest.raises(AttributeError):
        Car().max_speed = 1
