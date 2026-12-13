"""Сховище в оперативній пам'яті."""

from copy import deepcopy
from typing import Any

from project.task_7_3.storage import Storage


class MemoryStorage(Storage):
    """Зберігає копії значень у власному словнику."""

    def __init__(self) -> None:
        """Створити порожнє сховище."""
        self._data: dict[str, Any] = {}

    @staticmethod
    def _check_key(key: str) -> None:
        """Перевірити, що ключ є непорожнім рядком."""
        if not isinstance(key, str):
            raise TypeError("Ключ має бути рядком")
        if not key:
            raise ValueError("Ключ не може бути порожнім")

    def save(self, key: str, value: Any) -> None:
        """Зберегти копію значення."""
        self._check_key(key)
        self._data[key] = deepcopy(value)

    def load(self, key: str) -> Any:
        """Повернути копію значення; KeyError, якщо ключа немає."""
        self._check_key(key)
        return deepcopy(self._data[key])

    def delete(self, key: str) -> None:
        """Видалити ключ; KeyError, якщо ключа немає."""
        self._check_key(key)
        del self._data[key]

    def keys(self) -> list[str]:
        """Повернути новий список ключів."""
        return list(self._data)
