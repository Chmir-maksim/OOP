"""Місто (задача 12.4)."""


class City:
    """Місто.

    GRASP: Information Expert. Свою назву знає саме місто.
    """

    def __init__(self, name: str) -> None:
        """Створити місто; порожня назва -> ValueError."""
        if not name.strip():
            raise ValueError("Назва міста не може бути порожньою")
        self._name = name

    def city_name(self) -> str:
        """Повернути назву міста."""
        return self._name
