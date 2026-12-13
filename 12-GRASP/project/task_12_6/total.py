"""Підсумкова вартість квитків (задача 12.6)."""

from collections.abc import Iterable

from project.task_12_6.ticket import Ticket


def total(tickets: Iterable[Ticket], base: float) -> float:
    """Повернути суму цін квитків; від'ємна базова ціна -> ValueError."""
    if base < 0:
        raise ValueError("Базова ціна не може бути від'ємною")
    return round(sum(ticket.price(base) for ticket in tickets), 2)
