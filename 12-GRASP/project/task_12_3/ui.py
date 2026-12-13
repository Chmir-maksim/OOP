"""Тонкий UI без логіки (задача 12.3)."""

from collections.abc import Iterable

from project.task_12_3.todo_controller import TodoController


def run_ui(controller: TodoController, lines: Iterable[str]) -> list[str]:
    """Передати кожен рядок контролеру та повернути його відповіді."""
    return [controller.handle(line) for line in lines]
