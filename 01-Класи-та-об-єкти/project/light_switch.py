"""Задача 1.6: вимикач."""


class LightSwitch:
    """Вимикач зі станом увімкнено/вимкнено та лічильником перемикань."""

    def __init__(self, is_on: bool = False) -> None:
        if not isinstance(is_on, bool):
            raise TypeError("is_on має бути bool")
        self._on: bool = is_on
        self._switches: int = 0

    def toggle(self) -> None:
        """Перемикає стан."""
        self._on = not self._on
        self._switches += 1

    def is_on(self) -> bool:
        """Чи увімкнено."""
        return self._on

    def switches(self) -> int:
        """Кількість перемикань."""
        return self._switches
