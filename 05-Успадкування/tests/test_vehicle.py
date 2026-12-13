"""Тести задачі 5.2."""

import pytest

from project.task_5_2.bike import Bike
from project.task_5_2.car import Car
from project.task_5_2.truck import Truck
from project.task_5_2.vehicle import Vehicle


def test_wheels_and_types() -> None:
    """Кожен нащадок має свою кількість коліс."""
    vehicles = [Car("A", 100), Bike("B", 20), Truck("C", 80, 10)]
    assert [v.wheels() for v in vehicles] == [4, 2, 6]
    assert all(isinstance(v, Vehicle) for v in vehicles)


def test_describe_extends_base() -> None:
    """describe() містить базовий опис та доповнення."""
    text = Truck("MAN", 90, 20).describe()
    assert "MAN: 90 км/год, коліс: 6" in text
    assert "20 т" in text


def test_zero_boundary() -> None:
    """Нульові швидкість і вантажопідйомність допустимі."""
    truck = Truck("MAN", 0, 0)
    assert truck.speed == 0 and truck.capacity == 0


def test_invalid_data() -> None:
    """Некоректні дані відхиляються."""
    with pytest.raises(ValueError):
        Car("A", -1)
    with pytest.raises(ValueError):
        Bike("", 10)
    with pytest.raises(TypeError):
        Truck("C", 80, "10")  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        Car("A", 100, seats=0)
