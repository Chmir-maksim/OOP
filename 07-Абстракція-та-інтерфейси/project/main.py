"""Демонстрація задач 7.1-7.10. Запуск: python -m project.main."""

import sys

from project.task_7_1.circle import Circle
from project.task_7_1.rect import Rect
from project.task_7_2.inventory_report import InventoryReport
from project.task_7_2.sales_report import SalesReport
from project.task_7_3.backup import backup
from project.task_7_3.counting_storage import CountingStorage
from project.task_7_3.memory_storage import MemoryStorage
from project.task_7_4.bicycle import Bicycle
from project.task_7_4.car import Car
from project.task_7_4.plane import Plane
from project.task_7_5.circle import Circle as DrawableCircle
from project.task_7_5.label import Label
from project.task_7_5.render import render_all
from project.task_7_6.in_memory_repository import InMemoryRepository
from project.task_7_6.student import Student
from project.task_7_7.list_logger import ListLogger
from project.task_7_7.null_logger import NullLogger
from project.task_7_7.order_service import OrderService
from project.task_7_7.stream_logger import StreamLogger
from project.task_7_8.countdown import Countdown
from project.task_7_9.exclaim_plugin import ExclaimPlugin
from project.task_7_9.plugin_manager import PluginManager
from project.task_7_9.upper_plugin import UpperPlugin
from project.task_7_10.copy_file import copy
from project.task_7_10.memory_file import MemoryFile
from project.task_7_10.read_only_file import ReadOnlyFile


def main() -> None:
    """Показати роботу різних реалізацій та незалежність їх стану."""
    sys.stdout.reconfigure(encoding="utf-8")

    print("=== 7.1 Фігури ===")
    for shape in (Rect(3, 4), Circle(1)):
        print(shape.describe())

    print("\n=== 7.2 Звіти ===")
    for report in (SalesReport({"Чай": 120, "Кава": 340}), InventoryReport({"Чай": 7})):
        print(report.build())

    print("\n=== 7.3 Сховища ===")
    source, target = MemoryStorage(), CountingStorage(MemoryStorage())
    source.save("мова", "Python")
    print("Скопійовано:", backup(source, target))
    source.save("мова", "інша")
    print("Копія не змінилась:", target.load("мова"))
    print("Операції:", target.counts)

    print("\n=== 7.4 Транспорт ===")
    for vehicle in (Car(), Bicycle(), Plane()):
        print(f"{type(vehicle).__name__}: 450 км за {vehicle.travel_time(450):.2f} год")

    print("\n=== 7.5 Протокол Drawable ===")
    print(render_all([DrawableCircle(3), 42, Label("Привіт")]))

    print("\n=== 7.6 Репозиторій ===")
    first, second = InMemoryRepository(), InMemoryRepository()
    first.add(Student(1, "Анна"))
    print("Перший:", first.all())
    print("Другий (незалежний):", second.all())
    try:
        first.add(Student(1, "Борис"))
    except ValueError as error:
        print("Помилка:", error)

    print("\n=== 7.7 Логери ===")
    memory = ListLogger()
    for logger in (memory, StreamLogger(sys.stdout), NullLogger()):
        service = OrderService(logger)
        service.place_order("A1", 250)
        try:
            service.place_order("A2", -5)
        except ValueError:
            pass
    print("Записи ListLogger:", [(level.value, msg) for level, msg in memory.records])

    print("\n=== 7.8 Countdown ===")
    countdown = Countdown(5)
    print(list(countdown), 3 in countdown, countdown.index(3), countdown.count(3))

    print("\n=== 7.9 Плагіни ===")
    manager = PluginManager()
    manager.register(UpperPlugin)
    manager.register(ExclaimPlugin)
    print(manager.run_all("привіт"))

    print("\n=== 7.10 Файли ===")
    copied = MemoryFile()
    copy(ReadOnlyFile("вміст"), copied)
    print("Скопійовано:", copied.read())
    try:
        copy(copied, ReadOnlyFile(""))
    except TypeError as error:
        print("Помилка:", error)


if __name__ == "__main__":
    main()
