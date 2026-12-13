"""Черга відтворення."""

from project.task_6_7.media import Media


class MediaQueue:
    """Черга різнотипних медіа."""

    def __init__(self) -> None:
        """Створити порожню чергу."""
        self._items: list[Media] = []

    def add(self, media: Media) -> None:
        """Додати медіа в кінець черги."""
        if not isinstance(media, Media):
            raise TypeError("До черги можна додати лише Media")
        self._items.append(media)

    def total_duration(self) -> int:
        """Загальна тривалість у секундах."""
        return sum(media.duration() for media in self._items)

    def play_all(self) -> list[str]:
        """Відтворити всю чергу по порядку."""
        return [media.play() for media in self._items]
