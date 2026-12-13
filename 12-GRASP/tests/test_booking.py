"""Тести задачі 12.10."""

import pytest

from project.task_12_10.booking import Booking
from project.task_12_10.booking_controller import BookingController
from project.task_12_10.booking_repository import BookingRepository
from project.task_12_10.session import Session


@pytest.fixture
def setup() -> tuple[BookingController, BookingRepository]:
    """Контролер з одним сеансом на 5 місць (5-те - VIP)."""
    repo = BookingRepository()
    session = Session("Дюна", 100, 5, vip_seats=[5])
    return BookingController({"s1": session}, repo), repo


def test_successful_booking(setup) -> None:
    """Звичайне та VIP місця (перше й останнє)."""
    controller, repo = setup
    assert controller.book("s1", 1) == {"ok": True, "booking_id": 1, "price": 100}
    assert controller.book("s1", 5) == {"ok": True, "booking_id": 2, "price": 150}
    assert repo.find(2) == Booking("Дюна", 5, 150)


def test_taken_seat(setup) -> None:
    """Зайняте місце -> відповідь з помилкою, без запису."""
    controller, repo = setup
    controller.book("s1", 2)
    reply = controller.book("s1", 2)
    assert reply["ok"] is False
    assert "зайняте" in reply["error"]
    assert repo.count() == 1


@pytest.mark.parametrize("session_id, seat", [("s1", 0), ("s1", 6), ("x", 1)])
def test_missing_seat_or_session(setup, session_id: str, seat: int) -> None:
    """Неіснуюче місце чи сеанс."""
    controller, repo = setup
    reply = controller.book(session_id, seat)
    assert reply["ok"] is False
    assert reply["error"]
    assert repo.count() == 0 and repo.find(1) is None


def test_invalid_session() -> None:
    """Некоректні параметри сеансу."""
    with pytest.raises(ValueError):
        Session("X", -1, 5)
    with pytest.raises(ValueError):
        Session("X", 1, 0)
    with pytest.raises(ValueError):
        Session("X", 1, 5, vip_seats=[6])
