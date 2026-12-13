"""Сховище бронювань (задача 12.10)."""

from project.task_12_10.booking import Booking


class BookingRepository:
    """Сховище бронювань у пам'яті.

    GRASP: Pure Fabrication. Штучний клас, відповідальний лише за збереження.
    """

    def __init__(self) -> None:
        """Створити порожнє сховище."""
        self._bookings: dict[int, Booking] = {}

    def save(self, booking: Booking) -> int:
        """Зберегти бронювання та повернути його номер."""
        number = len(self._bookings) + 1
        self._bookings[number] = booking
        return number

    def find(self, number: int) -> Booking | None:
        """Знайти бронювання за номером або повернути None."""
        return self._bookings.get(number)

    def count(self) -> int:
        """Повернути кількість бронювань."""
        return len(self._bookings)
