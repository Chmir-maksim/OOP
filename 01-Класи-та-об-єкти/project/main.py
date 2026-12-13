"""Демонстрація роботи всіх класів: об'єкти мають незалежний стан."""
from project.book import Book
from project.car import Car
from project.counter import Counter
from project.library import Library
from project.light_switch import LightSwitch
from project.point import Point
from project.product import Product
from project.rectangle import Rectangle
from project.stack import Stack
from project.student import Student


def main() -> None:
    print("== 1.1 Point ==")
    p1, p2, p3 = Point(0, 0), Point(3, 4), Point(1, 1)
    p3.move(2, 3)
    print(p1, p2, p3, "| відстань p1-p2:", p1.distance_to(p2))
    print("початок координат:", p1.is_origin(), p2.is_origin(), p3.is_origin())

    print("\n== 1.2 Rectangle ==")
    r1, r2, r3 = Rectangle(2, 3), Rectangle(4, 4), Rectangle(5, 1)
    for r in (r1, r2, r3):
        print(r, "площа", r.area(), "периметр", r.perimeter(), "квадрат?", r.is_square())

    print("\n== 1.3 Counter ==")
    c1, c2 = Counter(), Counter()
    c1.increment(); c1.increment(); c2.decrement()
    print("c1 =", c1.value(), "c2 =", c2.value())
    c1.reset()
    print("після reset c1 =", c1.value(), "c2 =", c2.value())

    print("\n== 1.4 Book ==")
    b1 = Book("Кобзар", "Шевченко", 300)
    b2 = Book("Лісова пісня", "Леся Українка", 120)
    b1.read(150); b2.read(500)
    print(b1.title, f"{b1.progress():.0f}%", b1.is_finished())
    print(b2.title, f"{b2.progress():.0f}%", b2.is_finished())

    print("\n== 1.5 Student ==")
    s1, s2 = Student("Іваненко", [90, 75]), Student("Петренко")
    s2.add_grade(55); s2.add_grade(80)
    for s in (s1, s2):
        print(s.surname, "середня", s.average(), "краща", s.best(), "борг", s.has_debt())

    print("\n== 1.6 LightSwitch ==")
    l1, l2 = LightSwitch(), LightSwitch(True)
    l1.toggle(); l1.toggle(); l1.toggle()
    print("l1:", l1.is_on(), l1.switches(), "| l2:", l2.is_on(), l2.switches())

    print("\n== 1.7 Stack ==")
    st1, st2 = Stack(), Stack()
    st1.push(1); st1.push(2); st2.push(10)
    print("st1:", st1.peek(), st1.size(), "| st2:", st2.peek(), st2.size())
    print("pop:", st1.pop(), st1.pop(), st1.pop(), "порожній?", st1.is_empty())

    print("\n== 1.8 Product ==")
    pr1, pr2 = Product("Хліб", 30), Product("Молоко", 50, 10)
    pr1.set_discount(50)
    print(pr1.name, pr1.final_price(), pr1.total(3), "|", pr2.name, pr2.final_price(), pr2.total(2))

    print("\n== 1.9 Car ==")
    car1, car2 = Car("Toyota", 50, 8, 20), Car("BMW", 60, 10)
    car2.refuel(100)
    print("car1 проїхала", car1.drive(1000), "км; залишок", car1.range_left())
    print("car2 проїхала", car2.drive(100), "км; запас ходу", car2.range_left())

    print("\n== 1.10 Library ==")
    lib1, lib2 = Library(), Library()
    lib1.add(b1); lib1.add(b2); lib1.add(Book("Тіні", "Шевченко", 80))
    lib2.add(Book("Фауст", "Гете", 400))
    print("lib1:", lib1.total_pages(), lib1.longest(), lib1.find("Шевченко"))
    print("lib2:", lib2.total_pages(), lib2.longest())


if __name__ == "__main__":
    main()
