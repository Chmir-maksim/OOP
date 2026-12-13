"""Менеджер плагінів, що залежить лише від Plugin."""

from project.task_7_9.plugin import Plugin


class PluginManager:
    """Реєструє класи плагінів і застосовує їх по черзі."""

    def __init__(self) -> None:
        """Створити менеджер без плагінів."""
        self._plugins: list[Plugin] = []

    @property
    def names(self) -> list[str]:
        """Повернути назви плагінів у порядку реєстрації."""
        return [plugin.name for plugin in self._plugins]

    def register(self, cls: type[Plugin]) -> type[Plugin]:
        """Зареєструвати підклас Plugin; можна вживати як декоратор.

        TypeError — не підклас або абстрактний клас,
        ValueError — плагін із такою назвою вже є.
        """
        if not isinstance(cls, type) or not issubclass(cls, Plugin):
            raise TypeError("Можна реєструвати лише підкласи Plugin")
        plugin = cls()
        if plugin.name in self.names:
            raise ValueError(f"Плагін {plugin.name!r} вже зареєстровано")
        self._plugins.append(plugin)
        return cls

    def run_all(self, data: str) -> str:
        """Пропустити дані крізь усі плагіни."""
        if not isinstance(data, str):
            raise TypeError("Дані мають бути рядком")
        for plugin in self._plugins:
            data = plugin.run(data)
        return data
