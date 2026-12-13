"""Плагін знаку оклику."""

from project.task_7_9.plugin import Plugin


class ExclaimPlugin(Plugin):
    """Додає знак оклику в кінець тексту."""

    @property
    def name(self) -> str:
        """Назва плагіна."""
        return "exclaim"

    def run(self, data: str) -> str:
        """Повернути текст зі знаком оклику."""
        self._check(data)
        return data + "!"
