"""Задача 4.7: плейлист."""
from __future__ import annotations

from typing import Iterable, Iterator, overload


class Playlist:
    """Іменований список пісень (назв) з контейнерною поведінкою."""

    def __init__(self, name: str, songs: Iterable[str] | None = None) -> None:
        if not isinstance(name, str):
            raise TypeError("Назва має бути рядком")
        if not name.strip():
            raise ValueError("Назва плейлиста не може бути порожньою")
        items = list(songs) if songs is not None else []
        for s in items:
            if not isinstance(s, str):
                raise TypeError("Пісня має бути рядком")
            if not s.strip():
                raise ValueError("Назва пісні не може бути порожньою")
        self.name = name
        self._songs = items

    def __str__(self) -> str:
        return f"{self.name}: " + ", ".join(self._songs)

    def __repr__(self) -> str:
        return f"Playlist({self.name!r}, {self._songs!r})"

    def __len__(self) -> int:
        return len(self._songs)

    @overload
    def __getitem__(self, index: int) -> str: ...
    @overload
    def __getitem__(self, index: slice) -> Playlist: ...

    def __getitem__(self, index):
        if isinstance(index, slice):
            return Playlist(self.name, self._songs[index])
        return self._songs[index]

    def __contains__(self, song: object) -> bool:
        return song in self._songs

    def __iter__(self) -> Iterator[str]:
        return iter(self._songs)

    def __bool__(self) -> bool:
        return bool(self._songs)

    def __add__(self, other: object) -> Playlist:
        if not isinstance(other, Playlist):
            return NotImplemented
        return Playlist(f"{self.name} + {other.name}", self._songs + other._songs)

    def __iadd__(self, song: object) -> Playlist:
        """`playlist += "назва"` додає пісню (змінює плейлист на місці)."""
        if not isinstance(song, str):
            return NotImplemented
        if not song.strip():
            raise ValueError("Назва пісні не може бути порожньою")
        self._songs.append(song)
        return self

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Playlist):
            return NotImplemented
        return self.name == other.name and self._songs == other._songs

    __hash__ = None  # змінюваний об'єкт
