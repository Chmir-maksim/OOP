import pytest

from project.car import Car


def test_drive_and_range():
    c = Car("X", 50, 10, 20)
    assert c.range_left() == 200
    assert c.drive(100) == 100
    assert c.fuel == 10


def test_drive_limited_by_fuel():
    c = Car("X", 50, 10, 5)
    assert c.drive(1000) == 50
    assert c.fuel == 0 and c.range_left() == 0
    assert c.drive(10) == 0


def test_refuel_limited_by_capacity():
    c = Car("X", 50, 10, 40)
    assert c.refuel(30) == 10
    assert c.fuel == 50


def test_invalid_and_independence():
    with pytest.raises(ValueError):
        Car("X", 0, 10)
    with pytest.raises(ValueError):
        Car("X", 50, 0)
    with pytest.raises(ValueError):
        Car("X", 50, 10, 60)
    c, d = Car("X", 50, 10), Car("Y", 50, 10)
    c.refuel(10)
    assert d.fuel == 0
    with pytest.raises(ValueError):
        c.drive(-1)
    with pytest.raises(ValueError):
        c.refuel(-1)
