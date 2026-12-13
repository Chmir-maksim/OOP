"""Клієнт (задача 12.4)."""

from project.task_12_4.address import Address


class Customer:
    """Клієнт з адресою.

    GRASP: Low Coupling. Надає делегат city_name(), щоб зовнішній код не
    залежав від ланцюжка Customer -> Address -> City.
    """

    def __init__(self, name: str, address: Address) -> None:
        """Створити клієнта."""
        self._name = name
        self._address = address

    def city_name(self) -> str:
        """Повернути назву міста клієнта (делегат)."""
        return self._address.city_name()
