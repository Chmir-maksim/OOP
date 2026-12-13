"""Сповіщення електронною поштою."""

from project.task_6_2.notifier import Notifier


class EmailNotifier(Notifier):
    """Надсилає лист із повним текстом."""

    def _format(self, to: str, text: str) -> str:
        """Оформити лист."""
        return f"Email для {to}: {text}"
