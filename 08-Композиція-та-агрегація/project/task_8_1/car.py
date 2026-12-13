"""Автомобіль із власним двигуном."""

from math import isfinite

from project.task_8_1.engine import Engine


class Car:
    """Автомобіль (зв'язок з Engine: композиція та делегування).

    Двигун створюється всередині Car і назовні не видається.
    """

    def __init__(self, power: float) -> None:
        """Створити автомобіль і його двигун."""
        self._engine = Engine(power)
        self._mileage: float = 0

    @property
    def power(self) -> float:
        """Потужність двигуна."""
        return self._engine.power

    @property
    def is_running(self) -> bool:
        """Чи запущений двигун."""
        return self._engine.is_running

    @property
    def mileage(self) -> float:
        """Пробіг у кілометрах (лише для читання)."""
        return self._mileage

    def start(self) -> None:
        """Запустити двигун."""
        self._engine.start()

    def stop(self) -> None:
        """Зупинити двигун."""
        self._engine.stop()

    def drive(self, km: float) -> None:
        """Проїхати km кілометрів; RuntimeError, якщо двигун зупинений."""
        if isinstance(km, bool) or not isinstance(km, (int, float)):
            raise TypeError("Відстань має бути числом")
        if not isfinite(km) or km < 0:
            raise ValueError("Відстань має бути невід'ємною")
        if not self._engine.is_running:
            raise RuntimeError("Спочатку запустіть двигун")
        self._mileage += km
