"""Верхній регістр."""

from project.task_6_5.text_formatter import TextFormatter


class UpperFormatter(TextFormatter):
    """Переводить текст у верхній регістр."""

    def _apply(self, s: str) -> str:
        """Зробити всі літери великими."""
        return s.upper()
