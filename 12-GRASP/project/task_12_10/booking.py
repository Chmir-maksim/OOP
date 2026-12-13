"""Бронювання (задача 12.10)."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Booking:
    """Незмінний факт бронювання місця.

    GRASP: High Cohesion. Зберігає лише дані одного бронювання; створює його
    Session (принцип Creator).
    """

    session_title: str
    seat: int
    price: float
