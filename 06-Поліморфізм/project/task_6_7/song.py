"""Пісня."""

from project.task_6_7.media import Media


class Song(Media):
    """Пісня."""

    def play(self) -> str:
        """Відтворити пісню."""
        return f"Грає пісня «{self.title}»"
