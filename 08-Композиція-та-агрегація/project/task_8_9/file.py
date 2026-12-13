"""Файл."""


def check_name(name: str) -> None:
    """Перевірити назву файлу або папки."""
    if not isinstance(name, str):
        raise TypeError("Назва має бути рядком")
    if not name.strip() or "/" in name or name in (".", ".."):
        raise ValueError(f"Некоректна назва: {name!r}")


class File:
    """Незмінний файл — частина Folder (зв'язок: композиція)."""

    def __init__(self, name: str, size: int) -> None:
        """Створити файл із невід'ємним розміром."""
        check_name(name)
        if isinstance(size, bool) or not isinstance(size, int):
            raise TypeError("Розмір має бути цілим числом")
        if size < 0:
            raise ValueError("Розмір не може бути від'ємним")
        self._name = name
        self._size = size

    @property
    def name(self) -> str:
        """Назва файлу."""
        return self._name

    @property
    def size(self) -> int:
        """Розмір у байтах."""
        return self._size
