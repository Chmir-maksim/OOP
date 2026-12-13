"""Сховище рахунків (задача 12.7)."""

from project.task_12_7.invoice import Invoice


class InvoiceRepository:
    """Сховище рахунків у пам'яті.

    GRASP: Pure Fabrication. Штучний клас, якого немає в предметній області:
    бере на себе збереження, щоб Invoice лишався зв'язним.
    """

    def __init__(self) -> None:
        """Створити порожнє сховище."""
        self._invoices: dict[str, Invoice] = {}

    def save(self, invoice: Invoice) -> None:
        """Зберегти рахунок; той самий номер замінює попередній запис."""
        self._invoices[invoice.number] = invoice

    def find(self, number: str) -> Invoice | None:
        """Знайти рахунок за номером або повернути None."""
        return self._invoices.get(number)

    def total_amount(self) -> float:
        """Повернути загальну суму збережених рахунків."""
        return round(sum(i.amount for i in self._invoices.values()), 2)
