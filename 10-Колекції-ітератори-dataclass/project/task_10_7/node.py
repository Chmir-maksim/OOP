"""Вузол дерева пошуку."""

from dataclasses import dataclass
from typing import Any


@dataclass
class Node:
    """Значення та посилання на лівого й правого нащадків."""

    value: Any
    left: "Node | None" = None
    right: "Node | None" = None
