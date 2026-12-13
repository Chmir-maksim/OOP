"""Адреса (задача 12.4)."""

from project.task_12_4.city import City


class Address:
    """Поштова адреса.

    GRASP: Low Coupling. Делегує запит назви міста й не відкриває об'єкт City.
    """

    def __init__(self, street: str, city: City) -> None:
        """Створити адресу з вулиці та міста."""
        self._street = street
        self._city = city

    def city_name(self) -> str:
        """Повернути назву міста (делегат)."""
        return self._city.city_name()
