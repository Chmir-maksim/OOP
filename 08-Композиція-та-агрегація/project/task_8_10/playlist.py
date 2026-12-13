"""Список відтворення."""

from __future__ import annotations

from copy import deepcopy

from project.task_8_10.song import Song


class Playlist:
    """Список відтворення (зв'язок з Song: композиція).

    Пісні створює сам список. Виняток — shallow_copy(): копія навмисно
    ділить ті самі об'єкти Song з оригіналом (для порівняння з deep_copy()).
    """

    def __init__(self, name: str) -> None:
        """Створити порожній список."""
        if not isinstance(name, str):
            raise TypeError("Назва має бути рядком")
        if not name.strip():
            raise ValueError("Назва не може бути порожньою")
        self._name = name
        self._songs: list[Song] = []

    @property
    def name(self) -> str:
        """Назва списку."""
        return self._name

    def add_song(self, title: str, artist: str, duration: int) -> Song:
        """Створити пісню та додати її в кінець."""
        song = Song(title, artist, duration)
        self._songs.append(song)
        return song

    def songs(self) -> tuple[Song, ...]:
        """Пісні списку (сам склад змінити не можна)."""
        return tuple(self._songs)

    def shallow_copy(self) -> Playlist:
        """Новий список із тими самими об'єктами пісень."""
        clone = Playlist(self._name)
        clone._songs = list(self._songs)
        return clone

    def deep_copy(self) -> Playlist:
        """Повністю незалежна копія разом із піснями."""
        return deepcopy(self)
