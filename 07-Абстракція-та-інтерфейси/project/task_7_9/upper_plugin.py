"""Плагін верхнього регістру."""

from project.task_7_9.plugin import Plugin


class UpperPlugin(Plugin):
    """Переводить текст у верхній регістр."""

    @property
    def name(self) -> str:
        """Назва плагіна."""
        return "upper"

    def run(self, data: str) -> str:
        """Повернути текст великими літерами."""
        self._check(data)
        return data.upper()
