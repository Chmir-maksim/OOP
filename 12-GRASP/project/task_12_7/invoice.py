"""Рахунок (задача 12.7)."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Invoice:
    """Рахунок із номером та сумою.

    GRASP: High Cohesion. Містить лише дані рахунку; збереження винесено до
    InvoiceRepository (Pure Fabrication).
    """

    number: str
    amount: float

    def __post_init__(self) -> None:
        """Перевірити дані; порожній номер чи від'ємна сума -> ValueError."""
        if not self.number.strip():
            raise ValueError("Номер рахунку не може бути порожнім")
        if self.amount < 0:
            raise ValueError("Сума не може бути від'ємною")
