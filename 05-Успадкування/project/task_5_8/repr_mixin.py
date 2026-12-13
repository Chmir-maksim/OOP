"""Міксин автоматичного представлення."""


class ReprMixin:
    """Будує __repr__ за атрибутами об'єкта."""

    def __repr__(self) -> str:
        """Повернути рядок виду Клас(атрибут=значення, ...)."""
        fields = ", ".join(f"{key}={value!r}" for key, value in vars(self).items())
        return f"{type(self).__name__}({fields})"
