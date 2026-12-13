"""Тести задачі 8.2."""

from dataclasses import FrozenInstanceError

import pytest

from project.task_8_2.computer import Computer
from project.task_8_2.part_info import PartInfo


def make(price: float = 100) -> Computer:
    """Комп'ютер з однаковою ціною деталей."""
    return Computer(
        PartInfo("Cpu", "6 ядер", price),
        PartInfo("Ram", "16 ГБ", price),
        PartInfo("Ssd", "1 ТБ", price),
    )


def test_price_and_spec() -> None:
    """Сума та специфікація всіх трьох деталей."""
    computer = make(100.5)
    assert computer.total_price() == 301.5
    lines = computer.spec().splitlines()
    assert [line.split(":")[0] for line in lines] == ["CPU", "RAM", "Disk"]
    assert "16 ГБ" in lines[1]


def test_zero_price() -> None:
    """Нульова ціна допустима."""
    assert make(0).total_price() == 0


@pytest.mark.parametrize(
    "args, error",
    [
        (("", "x", 1), ValueError),
        (("x", " ", 1), ValueError),
        (("x", "y", -1), ValueError),
        (("x", "y", float("inf")), ValueError),
        (("x", "y", "1"), TypeError),
        ((5, "y", 1), TypeError),
    ],
)
def test_invalid_part(args: tuple, error: type[Exception]) -> None:
    """Некоректний опис деталі."""
    with pytest.raises(error):
        PartInfo(*args)


def test_parts_cannot_be_injected_or_changed() -> None:
    """Описи незмінні, а замість них не можна передати сторонній об'єкт."""
    info = PartInfo("Cpu", "6 ядер", 1)
    with pytest.raises(FrozenInstanceError):
        info.price = 0
    with pytest.raises(TypeError):
        Computer(info, info, "disk")
