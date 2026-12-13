"""Резервне копіювання між сховищами."""

from project.task_7_3.storage import Storage


def backup(src: Storage, dst: Storage) -> int:
    """Скопіювати всі записи з src у dst та повернути їх кількість."""
    if not isinstance(src, Storage) or not isinstance(dst, Storage):
        raise TypeError("src і dst мають бути реалізаціями Storage")
    keys = src.keys()
    for key in keys:
        dst.save(key, src.load(key))
    return len(keys)
