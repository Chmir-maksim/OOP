"""Контролер списку справ (задача 12.3)."""

from project.task_12_3.todo_list import TodoList


class TodoController:
    """Обробник текстових команд користувача.

    GRASP: Controller. Першим приймає системну подію від UI, перетворює її на
    виклик моделі та формує текстову відповідь.
    """

    def __init__(self, todo_list: TodoList) -> None:
        """Зв'язати контролер із моделлю."""
        self._todo = todo_list

    def handle(self, command: str) -> str:
        """Виконати `add текст`, `done N` або `list` та повернути відповідь."""
        name, _, argument = command.strip().partition(" ")
        argument = argument.strip()
        try:
            if name == "add":
                return f"Додано #{self._todo.add(argument)}: {argument}"
            if name == "done":
                return self._done(argument)
            if name == "list" and not argument:
                return self._list()
        except ValueError as error:
            return f"Помилка: {error}"
        return f"Помилка: невідома команда «{command}»"

    def _done(self, argument: str) -> str:
        """Обробити команду `done N`."""
        if not argument.isdecimal():
            raise ValueError("Очікується номер справи: done N")
        self._todo.complete(int(argument))
        return f"Виконано #{int(argument)}"

    def _list(self) -> str:
        """Сформувати текст зі списком справ."""
        items = self._todo.items()
        if not items:
            return "Список порожній"
        return "\n".join(
            f"{number}. [{'x' if item.done else ' '}] {item.text}"
            for number, item in enumerate(items, start=1)
        )
