"""Пісня."""


class Song:
    """Пісня — частина Playlist (зв'язок: композиція).

    Назву можна змінювати, але лише на коректну.
    """

    def __init__(self, title: str, artist: str, duration: int) -> None:
        """Створити пісню; тривалість задається в секундах."""
        self.title = title
        self._check_text(artist)
        if isinstance(duration, bool) or not isinstance(duration, int):
            raise TypeError("Тривалість має бути цілим числом")
        if duration <= 0:
            raise ValueError("Тривалість має бути додатною")
        self._artist = artist
        self._duration = duration

    @staticmethod
    def _check_text(value: str) -> None:
        """Перевірити, що значення є непорожнім рядком."""
        if not isinstance(value, str):
            raise TypeError("Очікується рядок")
        if not value.strip():
            raise ValueError("Рядок не може бути порожнім")

    @property
    def title(self) -> str:
        """Назва пісні."""
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        """Перейменувати пісню."""
        self._check_text(value)
        self._title = value

    @property
    def artist(self) -> str:
        """Виконавець."""
        return self._artist

    @property
    def duration(self) -> int:
        """Тривалість у секундах."""
        return self._duration
