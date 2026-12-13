"""Звичайний текст."""

from collections.abc import Sequence

from project.task_6_9.document import Document


class PlainText(Document):
    """Документ без розмітки."""

    def heading(self, text: str, level: int) -> str:
        """Заголовок великими літерами."""
        return text.upper()

    def paragraph(self, text: str) -> str:
        """Абзац без змін."""
        return text

    def bullet_list(self, items: Sequence[str]) -> str:
        """Пункти з маркером."""
        return "\n".join(f"• {item}" for item in items)
