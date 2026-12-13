"""Демонстрація роботи класів лабораторної 2."""
from project.config import Config
from project.date import Date
from project.employee import Employee
from project.math_utils import MathUtils
from project.money import Money
from project.person import Person
from project.pizza import Pizza
from project.registry import Registry
from project.temperature import Temperature
from project.ticket import Ticket


def main() -> None:
    print("== 2.1 Employee ==")
    e1, e2, e3 = Employee("Анна"), Employee("Богдан", 20000), Employee("Ірина", 15000)
    e1.raise_salary(10)
    print(e1.salary, e2.salary, e3.salary, "| count =", Employee.count)

    print("\n== 2.2 Temperature ==")
    t1, t2, t3 = Temperature(25), Temperature.from_fahrenheit(212), Temperature.from_kelvin(0)
    print(t1.celsius, t2.celsius, t3.celsius, "| 25°C у °F:", t1.to_fahrenheit())
    print("is_valid(-300):", Temperature.is_valid(-300))

    print("\n== 2.3 Date ==")
    d1, d2 = Date(2024, 2, 10), Date.from_string("2023-02-10")
    print(d1, d1.days_in_month(), "|", d2, d2.days_in_month(), "| 1900 високосний?", Date.is_leap(1900))

    print("\n== 2.4 MathUtils ==")
    print(MathUtils.gcd(48, 18), MathUtils.is_prime(97), MathUtils.factorial(5), MathUtils.fibonacci(10))

    print("\n== 2.5 Config ==")
    c1, c2 = Config(), Config({"theme": "dark"})
    c1.set("language", "en")
    print("c1:", c1.get("theme"), c1.get("language"), "| c2:", c2.get("theme"), c2.get("language"))

    print("\n== 2.6 Ticket ==")
    Ticket.reset()
    tk1, tk2, tk3 = Ticket("A"), Ticket("B"), Ticket("C")
    print([tk1.id, tk2.id, tk3.id], "створено:", Ticket.created())

    print("\n== 2.7 Money ==")
    m1, m2, m3 = Money(1250), Money.from_float(3.5), Money.from_string("12.50")
    print(m1, "|", m2, "|", m3, "| рівні:", m1 == m3, "| to_float:", m2.to_float())

    print("\n== 2.8 Person ==")
    p1, p2 = Person("Іван", "Коваль"), Person.from_full_name("Олена Шевченко")
    print(p1.full_name(), p1.initials(), "|", p2.full_name(), p2.initials())

    print("\n== 2.9 Pizza ==")
    pz1, pz2 = Pizza(), Pizza(35)
    pz1.add("сир").add("гриби")
    print(pz1.toppings, pz1.price(), "|", pz2.toppings, pz2.price())

    print("\n== 2.10 Registry ==")
    Registry.clear()
    r1, r2, r3 = Registry("a"), Registry("b"), Registry("c")
    print([r.name for r in Registry.all()], Registry.find("b") is r2, Registry.find("z"))
    Registry.clear()
    print("після clear:", Registry.all())


if __name__ == "__main__":
    main()
