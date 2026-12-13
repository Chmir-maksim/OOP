"""Markdown."""

from collections.abc import Sequence

from project.task_6_9.document import Document


class Markdown(Document):
    """Документ у розмітці Markdown (текст вставляється без екранування)."""

    def heading(self, text: str, level: int) -> str:
        """Заголовок з решітками."""
        return f"{'#' * level} {text}"

    def paragraph(self, text: str) -> str:
        """Абзац без змін."""
        return text

    def bullet_list(self, items: Sequence[str]) -> str:
        """Пункти з дефісом."""
        return "\n".join(f"- {item}" for item in items)
