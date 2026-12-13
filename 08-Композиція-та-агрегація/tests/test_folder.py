"""Тести задачі 8.9."""

import pytest

from project.task_8_9.file import File
from project.task_8_9.folder import Folder


def make_tree() -> Folder:
    """root/{a.txt, dir/{b.txt, deep/c.txt}}."""
    root = Folder("root")
    root.add_file("a.txt", 1)
    folder = root.add_folder("dir")
    folder.add_file("b.txt", 2)
    folder.add_folder("deep").add_file("c.txt", 4)
    return root


def test_recursive_totals_and_find() -> None:
    """Розмір, кількість і шляхи рахуються рекурсивно."""
    root = make_tree()
    assert root.total_size() == 7 and root.count_files() == 3
    assert root.find("c.txt") == "root/dir/deep/c.txt"
    assert root.find("dir") == "root/dir"
    assert root.find("немає") is None


def test_empty_and_zero_size() -> None:
    """Порожня папка та файл нульового розміру."""
    root = Folder("root")
    root.add_folder("empty")
    assert root.total_size() == 0 and root.count_files() == 0
    root.add_file("zero", 0)
    assert root.total_size() == 0 and root.count_files() == 1


@pytest.mark.parametrize(
    "name, size, error",
    [
        ("", 1, ValueError),
        ("a/b", 1, ValueError),
        ("..", 1, ValueError),
        ("a", -1, ValueError),
        ("a", 1.5, TypeError),
        (7, 1, TypeError),
    ],
)
def test_invalid_file(name: object, size: object, error: type[Exception]) -> None:
    """Некоректні назва чи розмір."""
    with pytest.raises(error):
        File(name, size)


def test_duplicates_keep_state() -> None:
    """Зайнята назва не перезаписує вміст; файл незмінний."""
    root = make_tree()
    with pytest.raises(ValueError):
        root.add_file("dir", 100)
    with pytest.raises(ValueError):
        root.add_folder("a.txt")
    assert root.total_size() == 7 and root.count_files() == 3
    with pytest.raises(AttributeError):
        root.add_file("d", 1).size = 100
