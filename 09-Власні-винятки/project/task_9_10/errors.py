"""Винятки шарів застосунку."""


class LayerError(Exception):
    """Базовий виняток задачі 9.10."""


class NotFoundError(LayerError):
    """Репозиторій не знайшов запис."""

    def __init__(self, id: int) -> None:
        """Зберегти ідентифікатор запису."""
        super().__init__(f"Запис {id} не знайдено")
        self.id = id


class UserNotFoundError(LayerError):
    """Сервіс не знайшов користувача."""

    def __init__(self, user_id: int) -> None:
        """Зберегти ідентифікатор користувача."""
        super().__init__(f"Користувача {user_id} не знайдено")
        self.user_id = user_id


class BatchError(LayerError):
    """Частину елементів не вдалося обробити."""

    def __init__(self, errors: list[Exception], failed_items: list[object]) -> None:
        """Зберегти помилки та відповідні їм елементи."""
        super().__init__(f"Помилок під час обробки: {len(errors)}")
        self.errors = list(errors)
        self.failed_items = list(failed_items)
