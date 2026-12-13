"""Контролер бронювання (задача 12.10)."""

from collections.abc import Mapping
from typing import Any

from project.task_12_10.booking_error import BookingError
from project.task_12_10.booking_repository import BookingRepository
from project.task_12_10.session import Session

# Таблиця «відповідальність -> клас -> принцип GRASP»
#
# | Відповідальність                      | Клас                | Принцип GRASP      |
# |---------------------------------------|---------------------|--------------------|
# | Знати місця, зайнятість і базову ціну | Session             | Information Expert |
# | Створювати бронювання                 | Session             | Creator            |
# | Обчислювати ціну за категорією місця  | Standard, Vip       | Polymorphism       |
# | Приховати спосіб ціноутворення        | PriceRule           | Protected Variations |
# | Зберігати дані одного бронювання      | Booking             | High Cohesion      |
# | Зберігати та шукати бронювання        | BookingRepository   | Pure Fabrication   |
# | Приймати запит і формувати відповідь  | BookingController   | Controller         |
# | Посередник між запитом і моделлю      | BookingController   | Indirection        |
# | Повідомляти про порушення правил      | BookingError        | Low Coupling       |


class BookingController:
    """Приймає запити на бронювання.

    GRASP: Controller. Координує сеанс і сховище та перетворює помилки
    предметної області на відповідь, не виконуючи бізнес-логіку сам.
    """

    def __init__(
        self, sessions: Mapping[str, Session], repository: BookingRepository
    ) -> None:
        """Отримати сеанси за ідентифікаторами та сховище бронювань."""
        self._sessions = dict(sessions)
        self._repository = repository

    def book(self, session_id: str, seat: int) -> dict[str, Any]:
        """Забронювати місце та повернути відповідь із ключем "ok"."""
        session = self._sessions.get(session_id)
        if session is None:
            return {"ok": False, "error": f"Сеанс {session_id} не знайдено"}
        try:
            booking = session.book(seat)
        except BookingError as error:
            return {"ok": False, "error": str(error)}
        number = self._repository.save(booking)
        return {"ok": True, "booking_id": number, "price": booking.price}
