"""Папка."""

from __future__ import annotations

from project.task_8_9.file import File, check_name


class Folder:
    """Папка (зв'язок з File та вкладеними Folder: рекурсивна композиція).

    Вміст створює сама папка, тому цикли та спільні вузли неможливі.
    """

    def __init__(self, name: str) -> None:
        """Створити порожню папку."""
        check_name(name)
        self._name = name
        self._children: dict[str, File | Folder] = {}

    @property
    def name(self) -> str:
        """Назва папки."""
        return self._name

    def add_file(self, name: str, size: int) -> File:
        """Створити файл у папці."""
        file = File(name, size)
        self._attach(file)
        return file

    def add_folder(self, name: str) -> Folder:
        """Створити вкладену папку."""
        folder = Folder(name)
        self._attach(folder)
        return folder

    def _attach(self, child: File | Folder) -> None:
        """Додати вузол з унікальною в межах папки назвою."""
        if child.name in self._children:
            raise ValueError(f"Назва {child.name!r} уже зайнята")
        self._children[child.name] = child

    def total_size(self) -> int:
        """Сумарний розмір усіх файлів у дереві."""
        return sum(
            child.total_size() if isinstance(child, Folder) else child.size
            for child in self._children.values()
        )

    def count_files(self) -> int:
        """Кількість файлів у дереві."""
        return sum(
            child.count_files() if isinstance(child, Folder) else 1
            for child in self._children.values()
        )

    def find(self, name: str) -> str | None:
        """Шлях до першого файлу чи папки з такою назвою або None.

        Пошук у глибину в порядку додавання.
        """
        check_name(name)
        for child in self._children.values():
            if child.name == name:
                return f"{self._name}/{name}"
            if isinstance(child, Folder):
                path = child.find(name)
                if path is not None:
                    return f"{self._name}/{path}"
        return None
