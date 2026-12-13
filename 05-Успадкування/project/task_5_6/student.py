"""Студент."""

from project.task_5_6.person import Person, require_text


class Student(Person):
    """Людина, що навчається в групі."""

    def __init__(self, surname: str, age: int, group: str) -> None:
        """Викликати конструктор Person та зберегти групу."""
        super().__init__(surname, age)
        self.group: str = require_text(group, "Група")

    def info(self) -> str:
        """Розширити базову інформацію групою."""
        return f"{super().info()}, група: {self.group}"
