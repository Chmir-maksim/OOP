"""Викладач."""

from project.task_5_6.person import Person, require_text


class Teacher(Person):
    """Людина, що працює на кафедрі."""

    def __init__(self, surname: str, age: int, department: str) -> None:
        """Викликати конструктор Person та зберегти кафедру."""
        super().__init__(surname, age)
        self.department: str = require_text(department, "Кафедра")

    def info(self) -> str:
        """Розширити базову інформацію кафедрою."""
        return f"{super().info()}, кафедра: {self.department}"
