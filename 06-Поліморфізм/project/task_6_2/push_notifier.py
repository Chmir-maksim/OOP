"""Push-сповіщення."""

from project.task_6_2.notifier import Notifier


class PushNotifier(Notifier):
    """Надсилає push-сповіщення."""

    def _format(self, to: str, text: str) -> str:
        """Оформити push-сповіщення."""
        return f"Push для {to}: {text}"
