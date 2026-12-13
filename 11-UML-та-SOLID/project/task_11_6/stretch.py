"""Розтягування прямокутника."""

from project.task_11_6.rectangle import Rectangle
from project.validation import require_instance


def stretch(rect: Rectangle) -> Rectangle:
    """Повертає прямокутник 5×4 (площа 20); оригінал не змінюється."""
    require_instance(rect, Rectangle, "rect")
    return rect.with_width(5).with_height(4)
