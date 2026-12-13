"""Людина (без спільного предка з Duck і Robot)."""


class Person:
    """Людина з ім'ям."""

    def __init__(self, name: str) -> None:
        """Зберегти непорожнє ім'я."""
        if not isinstance(name, str):
            raise TypeError("Ім'я має бути рядком")
        if not name.strip():
            raise ValueError("Ім'я не може бути порожнім")
        self.name: str = name.strip()

    def quote(self) -> str:
        """Цитата людини."""
        return f"{self.name}: «Я мислю, отже існую»"
