"""Комп'ютер із комплектуючих."""

from project.task_8_2.cpu import CPU
from project.task_8_2.disk import Disk
from project.task_8_2.part_info import PartInfo
from project.task_8_2.ram import RAM


class Computer:
    """Комп'ютер (зв'язок з CPU, RAM, Disk: композиція).

    Приймає лише описи деталей, а самі деталі створює самостійно.
    """

    def __init__(self, cpu: PartInfo, ram: PartInfo, disk: PartInfo) -> None:
        """Зібрати комп'ютер."""
        self._parts = (CPU(cpu), RAM(ram), Disk(disk))

    def total_price(self) -> float:
        """Сумарна ціна деталей."""
        return round(sum(part.price for part in self._parts), 2)

    def spec(self) -> str:
        """Специфікація: по одному рядку на деталь."""
        return "\n".join(part.describe() for part in self._parts)
