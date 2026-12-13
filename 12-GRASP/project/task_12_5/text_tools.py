"""Робота з текстом (задача 12.5)."""

import re


class TextTools:
    """Перетворює текстові рядки.

    GRASP: High Cohesion. Усі методи працюють лише з текстом.
    """

    @staticmethod
    def slugify(text: str) -> str:
        """Перетворити рядок на slug: малі літери, слова через дефіс."""
        without_apostrophes = re.sub(r"['’ʼ]", "", text.lower())
        return re.sub(r"[\W_]+", "-", without_apostrophes).strip("-")

    @staticmethod
    def word_count(text: str) -> int:
        """Повернути кількість слів, розділених пробільними символами."""
        return len(text.split())
