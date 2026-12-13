"""Обрізання пробілів."""

from project.task_6_5.text_formatter import TextFormatter


class TrimFormatter(TextFormatter):
    """Прибирає пробіли на краях."""

    def _apply(self, s: str) -> str:
        """Обрізати пробіли."""
        return s.strip()
