"""Демонстрація задач 10.1-10.10. Запуск: python -m project.main."""

import sys
from dataclasses import FrozenInstanceError, asdict, replace

from project.task_10_1.point import Point
from project.task_10_1.student import Student
from project.task_10_2.money import Money
from project.task_10_3.cart import Cart
from project.task_10_4.countdown import Countdown
from project.task_10_4.fibonacci import Fibonacci
from project.task_10_5.generators import chunks, primes, take, windows
from project.task_10_6.sorted_list import SortedList
from project.task_10_7.bst import BST
from project.task_10_8.enums import Priority, Status
from project.task_10_8.task import Task
from project.task_10_8.task_utils import by_status, next_task
from project.task_10_9.employee import Employee
from project.task_10_9.employee_utils import dept_totals, sort_employees, top_n
from project.task_10_10.inventory import Inventory


def main() -> None:
    """Показати роботу всіх задач."""
    sys.stdout.reconfigure(encoding="utf-8")

    print("=== 10.1 Point і Student ===")
    print(Point(1, 2) == Point(1, 2), sorted([Point(2, 1), Point(1, 5)]))
    student = Student("Оля", grades=[90, 85])
    print(asdict(student))
    print(replace(student, group="КН-22"))

    print("\n=== 10.2 Money ===")
    price = Money(100)
    print(price.add(Money(50.5)), len({price, Money(100)}))
    try:
        price.amount = 0
    except FrozenInstanceError as error:
        print("Помилка:", error)

    print("\n=== 10.3 Cart ===")
    cart, empty = Cart(), Cart()
    cart.add("Хліб", 25.5, 2)
    print(cart.total(), empty.total())

    print("\n=== 10.4 Ітератори ===")
    fib, countdown = Fibonacci(8), Countdown(3)
    print(list(fib), list(fib))
    print(list(countdown), list(countdown))

    print("\n=== 10.5 Генератори ===")
    print(list(chunks(range(7), 3)))
    print(list(windows(range(4), 2)))
    print(list(take(primes(), 10)))

    print("\n=== 10.6 SortedList ===")
    numbers = SortedList([5, 1, 4])
    numbers.add(2)
    print(numbers, 4 in numbers, numbers[0])

    print("\n=== 10.7 BST ===")
    tree = BST([50, 30, 70, 20, 40])
    print(list(tree), len(tree), tree.height(), tree.min(), tree.max())

    print("\n=== 10.8 Завдання ===")
    tasks = [Task("Лекція", Priority.low), Task("Лабораторна", Priority.high)]
    print(next_task(tasks).title)
    tasks[1].advance()
    print([task.title for task in by_status(tasks, Status.doing)])

    print("\n=== 10.9 Працівники ===")
    staff = [
        Employee("Анна", "IT", 3000),
        Employee("Борис", "HR", 2000),
        Employee("Віра", "IT", 4000),
    ]
    print([employee.name for employee in sort_employees(staff)])
    print([employee.name for employee in top_n(staff, 2)])
    print(dept_totals(staff))

    print("\n=== 10.10 Inventory ===")
    stock = Inventory({"apple": 5})
    stock.update({"pear": 3})
    print(stock, stock.get("plum", 0), stock.total())
    print(stock.pop("apple"), list(stock.items()), stock == {"pear": 3})


if __name__ == "__main__":
    main()
