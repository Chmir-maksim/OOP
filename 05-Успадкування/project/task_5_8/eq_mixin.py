"""Міксин порівняння."""


class EqMixin:
    """Порівнює об'єкти одного класу за атрибутами.

    Об'єкти змінювані, тому нехешовані.
    """

    __hash__ = None  # type: ignore[assignment]

    def __eq__(self, other: object) -> bool:
        """Порівняти атрибути; для іншого типу повернути NotImplemented."""
        if type(other) is not type(self):
            return NotImplemented
        return vars(self) == vars(other)
