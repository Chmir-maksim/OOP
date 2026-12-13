"""Завдання."""

from dataclasses import dataclass

from project.task_10_8.enums import Priority, Status


@dataclass
class Task:
    """Завдання з назвою, пріоритетом і статусом."""

    title: str
    priority: Priority = Priority.medium
    status: Status = Status.todo

    def __post_init__(self) -> None:
        """Перевірити типи полів."""
        if not isinstance(self.title, str) or not self.title.strip():
            raise ValueError("Назва має бути непорожнім рядком")
        if not isinstance(self.priority, Priority):
            raise TypeError("priority має бути Priority")
        if not isinstance(self.status, Status):
            raise TypeError("status має бути Status")

    def advance(self) -> None:
        """Перейти до наступного стану: todo -> doing -> done."""
        if self.status is Status.done:
            raise ValueError("Завдання вже виконане")
        self.status = Status.doing if self.status is Status.todo else Status.done
