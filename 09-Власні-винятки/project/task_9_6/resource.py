"""Ресурс як клас-менеджер контексту."""

from types import TracebackType
from typing import Literal


class Resource:
    """Ресурс, що записує відкриття та закриття в журнал."""

    def __init__(self, name: str, log: list[str]) -> None:
        """Запам'ятати назву ресурсу та журнал."""
        self.name = name
        self.log = log

    def __enter__(self) -> "Resource":
        """Відкрити ресурс."""
        self.log.append(f"open {self.name}")
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> Literal[False]:
        """Закрити ресурс; виняток не гасити."""
        self.log.append(f"close {self.name}")
        return False
