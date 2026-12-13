"""Двигун автомобіля."""

from math import isfinite


class Engine:
    """Двигун — частина Car (зв'язок: композиція).

    Зберігає потужність і стан (запущений чи ні).
    """

    def __init__(self, power: float) -> None:
        """Створити зупинений двигун із додатною потужністю."""
        if isinstance(power, bool) or not isinstance(power, (int, float)):
            raise TypeError("Потужність має бути числом")
        if not isfinite(power) or power <= 0:
            raise ValueError("Потужність має бути додатною")
        self._power = power
        self._running = False

    @property
    def power(self) -> float:
        """Потужність двигуна."""
        return self._power

    @property
    def is_running(self) -> bool:
        """Чи запущений двигун."""
        return self._running

    def start(self) -> None:
        """Запустити двигун (повторний виклик нічого не змінює)."""
        self._running = True

    def stop(self) -> None:
        """Зупинити двигун (повторний виклик нічого не змінює)."""
        self._running = False
