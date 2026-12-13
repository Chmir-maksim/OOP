"""HTML."""

from collections.abc import Sequence
from html import escape

from project.task_6_9.document import Document


class Html(Document):
    """Фрагмент HTML з екрануванням тексту."""

    separator = "\n"

    def heading(self, text: str, level: int) -> str:
        """Тег h1-h6."""
        return f"<h{level}>{escape(text)}</h{level}>"

    def paragraph(self, text: str) -> str:
        """Тег p."""
        return f"<p>{escape(text)}</p>"

    def bullet_list(self, items: Sequence[str]) -> str:
        """Тег ul з пунктами li."""
        rows = "".join(f"<li>{escape(item)}</li>" for item in items)
        return f"<ul>{rows}</ul>"
