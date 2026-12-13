"""Сервіс замовлень, що залежить лише від Logger."""

import math
from numbers import Real

from project.task_7_7.log_level import LogLevel
from project.task_7_7.logger import Logger


class OrderService:
    """Приймає замовлення та журналює успіхи й помилки."""

    def __init__(self, logger: Logger) -> None:
        """Створити сервіс із заданим логером."""
        if not isinstance(logger, Logger):
            raise TypeError("Очікується реалізація Logger")
        self._logger = logger
        self._orders: dict[str, float] = {}

    @property
    def orders(self) -> dict[str, float]:
        """Повернути копію прийнятих замовлень."""
        return dict(self._orders)

    def place_order(self, order_id: str, amount: float) -> None:
        """Прийняти замовлення; помилку записати в журнал і передати далі."""
        try:
            self._check(order_id, amount)
        except (TypeError, ValueError) as error:
            self._logger.log(LogLevel.ERROR, f"Замовлення відхилено: {error}")
            raise
        self._orders[order_id] = float(amount)
        self._logger.log(LogLevel.INFO, f"Замовлення {order_id} прийнято")

    def _check(self, order_id: str, amount: float) -> None:
        """Перевірити дані нового замовлення."""
        if not isinstance(order_id, str):
            raise TypeError("Номер замовлення має бути рядком")
        if not order_id.strip():
            raise ValueError("Номер замовлення не може бути порожнім")
        if order_id in self._orders:
            raise ValueError(f"Замовлення {order_id} вже існує")
        if isinstance(amount, bool) or not isinstance(amount, Real):
            raise TypeError("Сума має бути числом")
        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("Сума має бути додатною")
