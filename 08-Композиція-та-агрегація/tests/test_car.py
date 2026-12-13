"""Тести задачі 8.1."""

import pytest

from project.task_8_1.car import Car


def test_drive_and_delegation() -> None:
    """Запуск делегується двигуну, пробіг накопичується."""
    car = Car(100)
    car.start()
    car.drive(10)
    car.drive(2.5)
    assert car.is_running and car.mileage == 12.5
    car.stop()
    assert not car.is_running


def test_stopped_engine_and_zero() -> None:
    """Без двигуна їхати не можна; нуль кілометрів — межа."""
    car = Car(100)
    with pytest.raises(RuntimeError):
        car.drive(5)
    car.start()
    car.drive(0)
    assert car.mileage == 0


@pytest.mark.parametrize(
    "km, error",
    [(-1, ValueError), (float("nan"), ValueError), ("5", TypeError), (True, TypeError)],
)
def test_invalid_distance(km: object, error: type[Exception]) -> None:
    """Некоректна відстань не змінює пробіг."""
    car = Car(100)
    car.start()
    with pytest.raises(error):
        car.drive(km)
    assert car.mileage == 0


def test_invariants() -> None:
    """Некоректна потужність; стан захищений і незалежний."""
    with pytest.raises(ValueError):
        Car(0)
    with pytest.raises(TypeError):
        Car("100")
    first, second = Car(100), Car(100)
    first.start()
    assert not second.is_running
    with pytest.raises(AttributeError):
        first.mileage = 100
