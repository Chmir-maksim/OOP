"""Відео."""

from project.task_6_7.media import Media


class Video(Media):
    """Відеоролик."""

    def play(self) -> str:
        """Відтворити відео."""
        return f"Показується відео «{self.title}»"
