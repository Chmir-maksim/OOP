"""Копіювання між будь-якими Readable та Writable."""

from project.task_7_10.readable import Readable
from project.task_7_10.writable import Writable


def copy(src: Readable, dst: Writable) -> None:
    """Записати вміст src у dst; TypeError за невідповідних типів."""
    if not isinstance(src, Readable):
        raise TypeError("Джерело має бути Readable")
    if not isinstance(dst, Writable):
        raise TypeError("Ціль має бути Writable")
    dst.write(src.read())
