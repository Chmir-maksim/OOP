"""Спільний предок способів пересування."""


class Mover:
    """Кінець кооперативного ланцюжка super()."""

    def __init__(self, name: str) -> None:
        """Зберегти ім'я та створити власний журнал пересувань."""
        if not isinstance(name, str):
            raise TypeError("Ім'я має бути рядком")
        if not name.strip():
            raise ValueError("Ім'я не може бути порожнім")
        super().__init__()
        self.name: str = name.strip()
        self.history: list[str] = []

    def move(self) -> list[str]:
        """Повернути порожній список: базовий крок ланцюжка."""
        return []
