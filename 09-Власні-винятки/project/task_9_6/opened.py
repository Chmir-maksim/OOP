"""Ресурс як функція-менеджер контексту."""

from collections.abc import Iterator
from contextlib import contextmanager


@contextmanager
def opened(name: str, log: list[str]) -> Iterator[str]:
    """Відкрити ресурс name і гарантовано закрити його на виході."""
    log.append(f"open {name}")
    try:
        yield name
    finally:
        log.append(f"close {name}")
