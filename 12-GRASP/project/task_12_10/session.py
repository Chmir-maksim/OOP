"""Кіносеанс (задача 12.10)."""

from collections.abc import Iterable

from project.task_12_10.booking import Booking
from project.task_12_10.booking_error import BookingError
from project.task_12_10.price_rules import PriceRule, Standard, Vip


class Session:
    """Сеанс із місцями та базовою ціною.

    GRASP: Information Expert, Creator. Сеанс знає свої місця, їхню
    зайнятість та ціну, тому сам перевіряє місце й створює Booking.
    """

    def __init__(
        self,
        title: str,
        price: float,
        seat_count: int,
        vip_seats: Iterable[int] = (),
    ) -> None:
        """Створити сеанс із місцями 1..seat_count; хибні дані -> ValueError."""
        vip = set(vip_seats)
        if price < 0 or seat_count < 1:
            raise ValueError("Хибна ціна або кількість місць")
        if not vip <= set(range(1, seat_count + 1)):
            raise ValueError("VIP-місця мають бути серед місць зали")
        self._title = title
        self._price = price
        self._rules: dict[int, PriceRule] = {
            seat: Vip() if seat in vip else Standard()
            for seat in range(1, seat_count + 1)
        }
        self._taken: set[int] = set()

    def book(self, seat: int) -> Booking:
        """Забронювати місце; неіснуюче чи зайняте -> BookingError."""
        if seat not in self._rules:
            raise BookingError(f"Місця {seat} не існує")
        if seat in self._taken:
            raise BookingError(f"Місце {seat} вже зайняте")
        self._taken.add(seat)
        price = self._rules[seat].apply(self._price)
        return Booking(self._title, seat, price)
