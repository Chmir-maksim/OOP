"""Доставка (задача 12.4)."""

from typing import Protocol


class HasCityName(Protocol):
    """Будь-який отримувач, що вміє назвати своє місто.

    GRASP: Low Coupling. Вузький контракт замість залежності від Customer.
    """

    def city_name(self) -> str:
        """Повернути назву міста."""
        ...


class Shipping:
    """Розрахунок вартості доставки.

    GRASP: Low Coupling. Залежить лише від методу city_name() і нічого не
    знає про Address та City.
    """

    def __init__(
        self, home_city: str = "Київ", home_cost: float = 50, other_cost: float = 90
    ) -> None:
        """Задати місто складу та тарифи; від'ємний тариф -> ValueError."""
        if home_cost < 0 or other_cost < 0:
            raise ValueError("Тариф не може бути від'ємним")
        self._home_city = home_city.casefold()
        self._home_cost = home_cost
        self._other_cost = other_cost

    def cost(self, customer: HasCityName) -> float:
        """Повернути вартість доставки отримувачу."""
        if customer.city_name().casefold() == self._home_city:
            return self._home_cost
        return self._other_cost
