"""Тести задачі 12.3."""

import pytest

from project.task_12_3.todo_controller import TodoController
from project.task_12_3.todo_list import TodoList
from project.task_12_3.ui import run_ui


@pytest.fixture
def controller() -> TodoController:
    """Контролер із порожнім списком."""
    return TodoController(TodoList())


def test_scenario(controller: TodoController) -> None:
    """Додавання, виконання, перегляд через UI."""
    replies = run_ui(controller, ["add хліб", "add молоко", "done 2", "list"])
    assert replies[0] == "Додано #1: хліб"
    assert replies[2] == "Виконано #2"
    assert replies[3] == "1. [ ] хліб\n2. [x] молоко"


def test_empty_list(controller: TodoController) -> None:
    """Порожній список."""
    assert controller.handle("list") == "Список порожній"
    assert run_ui(controller, []) == []


@pytest.mark.parametrize(
    "command", ["", "add", "add    ", "done", "done x", "done 0", "done 1", "fly"]
)
def test_bad_commands(controller: TodoController, command: str) -> None:
    """Некоректні команди повертають помилку, а не виняток."""
    assert controller.handle(command).startswith("Помилка")
    assert controller.handle("list") == "Список порожній"
