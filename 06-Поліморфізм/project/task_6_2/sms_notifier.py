"""SMS-сповіщення."""

from project.task_6_2.notifier import Notifier


class SmsNotifier(Notifier):
    """Надсилає SMS, обрізаючи текст до LIMIT символів."""

    LIMIT: int = 20

    def _format(self, to: str, text: str) -> str:
        """Оформити SMS з обрізаним текстом."""
        return f"SMS для {to}: {text[:self.LIMIT]}"
