"""Замовлення."""

from dataclasses import dataclass

from project.validation import require_number, require_text


@dataclass(frozen=True)
class Order:
    """Замовлення з ідентифікатором, поштою клієнта та сумою."""

    order_id: str
    email: str
    total: float

    def __post_init__(self) -> None:
        """Перевіряє поля."""
        require_text(self.order_id, "order_id")
        require_text(self.email, "email")
        require_number(self.total, "total", 0.01)
