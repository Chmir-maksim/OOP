"""Розворот рядка."""

from project.task_6_5.text_formatter import TextFormatter


class ReverseFormatter(TextFormatter):
    """Записує текст задом наперед."""

    def _apply(self, s: str) -> str:
        """Розвернути рядок."""
        return s[::-1]
