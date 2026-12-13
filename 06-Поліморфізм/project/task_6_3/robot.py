"""Робот (без спільного предка з Person і Duck)."""


class Robot:
    """Робот із серійним номером."""

    def __init__(self, serial: int) -> None:
        """Зберегти невід'ємний цілий серійний номер."""
        if isinstance(serial, bool) or not isinstance(serial, int):
            raise TypeError("Серійний номер має бути цілим числом")
        if serial < 0:
            raise ValueError("Серійний номер не може бути від'ємним")
        self.serial: int = serial

    def quote(self) -> str:
        """Цитата робота."""
        return f"Робот №{self.serial}: «Біп-буп»"
