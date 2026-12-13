"""Винятки повторних спроб."""


class RetryError(Exception):
    """Усі спроби вичерпано."""

    def __init__(self, errors: list[BaseException]) -> None:
        """Зберегти помилки всіх спроб у порядку виникнення."""
        super().__init__(f"Усі спроби ({len(errors)}) завершилися помилкою")
        self.errors = list(errors)
