"""Подкаст."""

from project.task_6_7.media import Media


class Podcast(Media):
    """Випуск подкасту."""

    def play(self) -> str:
        """Відтворити подкаст."""
        return f"Звучить подкаст «{self.title}»"
