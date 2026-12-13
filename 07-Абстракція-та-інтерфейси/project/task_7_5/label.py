"""Текстовий напис (без наслідування Drawable)."""


class Label:
    """Напис із непорожнім текстом."""

    def __init__(self, text: str) -> None:
        """Створити напис."""
        if not isinstance(text, str):
            raise TypeError("Текст має бути рядком")
        if not text.strip():
            raise ValueError("Текст не може бути порожнім")
        self._text = text

    def draw(self) -> str:
        """Повернути напис у дужках."""
        return f"[{self._text}]"
