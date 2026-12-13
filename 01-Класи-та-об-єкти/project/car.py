"""Задача 1.9: автомобіль."""
import math


def _num(value: float, name: str) -> float:
    """Перевіряє, що значення — скінченне число (не bool)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} має бути числом")
    if not math.isfinite(value):
        raise ValueError(f"{name} має бути скінченним")
    return value


class Car:
    """Автомобіль: марка, місткість бака, рівень пального, витрата на 100 км."""

    def __init__(self, brand: str, tank_capacity: float, consumption: float, fuel: float = 0) -> None:
        if not isinstance(brand, str) or not brand.strip():
            raise ValueError("brand не може бути порожнім")
        if _num(tank_capacity, "tank_capacity") <= 0:
            raise ValueError("tank_capacity має бути додатною")
        if _num(consumption, "consumption") <= 0:
            raise ValueError("consumption має бути додатною")
        if not 0 <= _num(fuel, "fuel") <= tank_capacity:
            raise ValueError("fuel має бути в межах 0..tank_capacity")
        self.brand: str = brand
        self.tank_capacity: float = tank_capacity
        self.consumption: float = consumption
        self.fuel: float = fuel

    def refuel(self, l: float) -> float:
        """Заправляє l літрів (не більше за місткість). Повертає фактично залиті літри."""
        if _num(l, "l") < 0:
            raise ValueError("l не може бути від'ємним")
        added = min(l, self.tank_capacity - self.fuel)
        self.fuel += added
        return added

    def range_left(self) -> float:
        """Запас ходу в км."""
        return self.fuel / self.consumption * 100

    def drive(self, km: float) -> float:
        """Їде km км; повертає фактично пройдену відстань (обмежену пальним)."""
        if _num(km, "km") < 0:
            raise ValueError("km не може бути від'ємним")
        driven = min(km, self.range_left())
        self.fuel = max(0.0, self.fuel - driven * self.consumption / 100)
        return driven
