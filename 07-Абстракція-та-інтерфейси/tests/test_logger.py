"""Тести задачі 7.7."""

from io import StringIO

import pytest

from project.task_7_7.list_logger import ListLogger
from project.task_7_7.log_level import LogLevel
from project.task_7_7.logger import Logger
from project.task_7_7.null_logger import NullLogger
from project.task_7_7.order_service import OrderService
from project.task_7_7.stream_logger import StreamLogger


def test_success_and_error_logged() -> None:
    """Успішні та помилкові замовлення потрапляють у журнал."""
    logger = ListLogger()
    service = OrderService(logger)
    service.place_order("A1", 100)
    with pytest.raises(ValueError):
        service.place_order("A1", 100)
    assert [level for level, _ in logger.records] == [LogLevel.INFO, LogLevel.ERROR]
    assert service.orders == {"A1": 100.0}


def test_stream_and_null() -> None:
    """Той самий сервіс працює з іншими логерами."""
    stream = StringIO()
    OrderService(StreamLogger(stream)).place_order("B2", 0.01)
    assert stream.getvalue() == "[INFO] Замовлення B2 прийнято\n"
    silent = OrderService(NullLogger())
    silent.place_order("B2", 1)
    assert silent.orders == {"B2": 1.0}


@pytest.mark.parametrize(
    ("order_id", "amount", "error"),
    [("", 1, ValueError), ("C", 0, ValueError), ("C", "5", TypeError)],
)
def test_invalid_order(order_id: str, amount: float, error: type) -> None:
    """Некоректне замовлення не зберігається, але логується."""
    logger = ListLogger()
    service = OrderService(logger)
    with pytest.raises(error):
        service.place_order(order_id, amount)
    assert service.orders == {}
    assert logger.records[0][0] is LogLevel.ERROR


def test_invalid_logger_and_abstract() -> None:
    """Некоректні аргументи та пряме створення Logger."""
    with pytest.raises(TypeError):
        OrderService(print)
    with pytest.raises(TypeError):
        StreamLogger(None)
    with pytest.raises(TypeError):
        NullLogger().log("INFO", "x")
    with pytest.raises(ValueError):
        ListLogger().log(LogLevel.INFO, "  ")
    with pytest.raises(TypeError):
        Logger()
