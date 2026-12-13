"""Демонстрація задач 8.1-8.10. Запуск: python -m project.main."""

import gc
import sys

from project.task_8_1.car import Car
from project.task_8_2.computer import Computer
from project.task_8_2.part_info import PartInfo
from project.task_8_3.book import Book
from project.task_8_3.library import Library
from project.task_8_3.reader import Reader
from project.task_8_4.employee import Employee
from project.task_8_4.team import Team
from project.task_8_5.order import Order
from project.task_8_5.product import Product
from project.task_8_6.stack import Stack
from project.task_8_7.fake_transport import FakeTransport
from project.task_8_7.notifier import Notifier
from project.task_8_8.combat import attack
from project.task_8_8.units import Orc, Rock, Tower
from project.task_8_9.folder import Folder
from project.task_8_10.playlist import Playlist


def main() -> None:
    """Показати роботу об'єктів та незалежність і зв'язки їх стану."""
    sys.stdout.reconfigure(encoding="utf-8")

    print("=== 8.1 Автомобіль (композиція) ===")
    first, second = Car(100), Car(150)
    try:
        first.drive(10)
    except RuntimeError as error:
        print("Помилка:", error)
    first.start()
    first.drive(10)
    print("Пробіг:", first.mileage, "| другий двигун запущений:", second.is_running)

    print("\n=== 8.2 Комп'ютер (композиція) ===")
    computer = Computer(
        PartInfo("Ryzen 5", "6 ядер", 6000),
        PartInfo("DDR5", "16 ГБ", 2500),
        PartInfo("SSD", "1 ТБ", 3000),
    )
    print(computer.spec())
    print("Разом:", computer.total_price())

    print("\n=== 8.3 Бібліотека (агрегація) ===")
    book, other = Book("Кобзар", "Шевченко"), Book("Місто", "Підмогильний")
    library, reader = Library([book, other]), Reader("Анна")
    reader.borrow(library, "Кобзар")
    print("У читача:", [b.title for b in reader.books()])
    print("У бібліотеці:", [b.title for b in library.books()])
    reader.give_back(library, "Кобзар")
    del library
    gc.collect()
    print("Книги живуть без бібліотеки:", book.title, "та", other.title)

    print("\n=== 8.4 Команди (агрегація «багато до багатьох») ===")
    ivan, olha = Employee("Іван", 30000), Employee("Ольга", 40000)
    backend, mobile = Team("Backend"), Team("Mobile")
    backend.add_member(ivan)
    backend.add_member(olha)
    mobile.add_member(ivan)
    print("Команди Івана:", [t.name for t in ivan.teams()])
    print("Зарплати Backend:", backend.total_salary())
    backend.remove_member(ivan)
    print("Після видалення:", [t.name for t in ivan.teams()], backend.total_salary())

    print("\n=== 8.5 Замовлення (композиція) ===")
    order, empty = Order(), Order()
    tea = Product("Чай", 45.5)
    order.add(tea, 2)
    order.add(tea, 1)
    print([(line.product.name, line.qty) for line in order.lines()], order.total())
    print("Інше замовлення незалежне:", empty.lines())

    print("\n=== 8.6 Стек (делегування) ===")
    stack: Stack[int] = Stack()
    stack.push(1)
    stack.push(2)
    print(stack.peek(), stack.pop(), stack.size(), hasattr(stack, "append"))

    print("\n=== 8.7 Сповіщення (залежність) ===")
    fake = FakeTransport()
    Notifier(fake).notify("user@example.com", "Лабораторну здано")
    print(fake.messages)

    print("\n=== 8.8 Компоненти ===")
    orc, tower, rock = Orc(), Tower(), Rock()
    orc.move(1)
    print("Позиція орка:", orc.position)
    print("Вежа після удару орка:", attack(orc, tower))
    print("Орк після удару вежі:", attack(tower, orc))
    try:
        attack(rock, orc)
    except TypeError as error:
        print("Помилка:", error)

    print("\n=== 8.9 Файлова система (рекурсивна композиція) ===")
    root = Folder("root")
    docs = root.add_folder("docs")
    docs.add_file("lab.txt", 120)
    root.add_file("readme.md", 30)
    print(root.total_size(), root.count_files(), root.find("lab.txt"), root.find("x"))

    print("\n=== 8.10 Плейлист: поверхнева та глибока копії ===")
    original = Playlist("Улюблене")
    original.add_song("Старт", "Гурт", 180)
    deep = original.deep_copy()
    deep.songs()[0].title = "Зміна в глибокій"
    print("Після deep_copy:", original.songs()[0].title)
    shallow = original.shallow_copy()
    shallow.songs()[0].title = "Зміна в поверхневій"
    print("Після shallow_copy:", original.songs()[0].title)


if __name__ == "__main__":
    main()
