"""Демонстрація задач 5.1-5.10. Запуск: python -m project.main."""

from project.task_5_1.cat import Cat
from project.task_5_1.cow import Cow
from project.task_5_1.dog import Dog
from project.task_5_2.bike import Bike
from project.task_5_2.car import Car
from project.task_5_2.truck import Truck
from project.task_5_3.developer import Developer
from project.task_5_3.manager import Manager
from project.task_5_3.payroll import total_payroll
from project.task_5_4.rectangle import Rectangle
from project.task_5_4.square import Square
from project.task_5_5.checking_account import CheckingAccount
from project.task_5_5.savings_account import SavingsAccount
from project.task_5_6.search import find_students
from project.task_5_6.student import Student
from project.task_5_6.teacher import Teacher
from project.task_5_7.duck import Duck
from project.task_5_8.book import Book
from project.task_5_8.point import Point
from project.task_5_9.counting_stack import CountingStack
from project.task_5_9.limited_stack import LimitedStack
from project.task_5_9.stack_overflow_error import StackOverflowError
from project.task_5_10.armor import Armor
from project.task_5_10.inventory import Inventory
from project.task_5_10.potion import Potion
from project.task_5_10.weapon import Weapon


def main() -> None:
    """Показати роботу об'єктів, MRO та незалежність їхнього стану."""
    print("=== 5.1 Тварини ===")
    for animal in (Dog("Рекс", "вівчарка"), Cat("Мурка"), Cow("Зірка", 18)):
        print(animal.intro())

    print("\n=== 5.2 Транспорт ===")
    for vehicle in (Car("Toyota", 180), Bike("Giant", 30), Truck("MAN", 110, 20)):
        print(vehicle.describe())

    print("\n=== 5.3 Зарплата ===")
    staff = [Manager("Олена", 40000, 8000), Developer("Ігор", 35000, "senior")]
    for employee in staff:
        print(f"{employee.name}: {employee.pay():.2f}")
    print(f"Разом: {total_payroll(staff):.2f}")

    print("\n=== 5.4 Фігури ===")
    for shape in (Rectangle(3, 4), Square(5)):
        print(shape.describe())
    print("MRO Square:", [c.__name__ for c in Square.__mro__])

    print("\n=== 5.5 Рахунки ===")
    savings = SavingsAccount(1000, 0.1)
    other = SavingsAccount(1000, 0.1)
    savings.add_interest()
    print(f"Ощадний: {savings.balance:.2f}; другий не змінився: {other.balance:.2f}")
    checking = CheckingAccount(100, 50)
    checking.withdraw(130)
    print(f"Поточний після зняття 130: {checking.balance:.2f}")
    try:
        checking.withdraw(30)
    except ValueError as error:
        print("Відмова:", error)

    print("\n=== 5.6 Люди ===")
    people = [Student("Коваль", 19, "КН-21"), Teacher("Шевченко", 45, "ПЗ")]
    for person in people:
        print(person.info())
    print("Студенти:", [s.surname for s in find_students(people)])

    print("\n=== 5.7 Качка ===")
    donald, daisy = Duck("Дональд"), Duck("Дейзі")
    print("MRO:", " > ".join(Duck.mro_names()))
    print(f"{donald.name}: {', '.join(donald.move())}")
    print(f"Журнал {donald.name}: {donald.history}; {daisy.name}: {daisy.history}")

    print("\n=== 5.8 Міксини ===")
    first, second = Point(1, 2), Point(1, 2)
    print(first, "==", second, "->", first == second)
    second.x = 10
    print("Після зміни другої:", first, second, "->", first == second)
    print(Book("Кобзар", "Т. Шевченко", 1840))

    print("\n=== 5.9 Стеки ===")
    limited = LimitedStack(2)
    limited.push(1)
    limited.push(2)
    try:
        limited.push(3)
    except StackOverflowError as error:
        print(error)
    counting, untouched = CountingStack(), CountingStack()
    counting.push("a")
    counting.push("b")
    print(f"Викликів push: {counting.push_count}; в іншому стеку: {untouched.push_count}")

    print("\n=== 5.10 Інвентар ===")
    bag, empty_bag = Inventory(), Inventory()
    for item in (Weapon("Меч", 5, 30), Weapon("Лук", 2, 18),
                 Potion("Зілля", 0.5, 50), Armor("Щит", 7, 15)):
        bag.add(item)
        print(item.describe())
    print(f"Загальна вага: {bag.total_weight():g}; порожній: {empty_bag.total_weight():g}")
    print("Зброя:", [w.name for w in bag.of_type(Weapon)])
    best = bag.strongest_weapon()
    if best is not None:
        print("Найсильніша:", best.name)


if __name__ == "__main__":
    main()
