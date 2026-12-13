"""Тести задачі 12.4."""

import pytest

from project.task_12_4.address import Address
from project.task_12_4.city import City
from project.task_12_4.customer import Customer
from project.task_12_4.shipping import Shipping


def make_customer(city: str) -> Customer:
    """Створити клієнта з вказаного міста."""
    return Customer("Іван", Address("Центральна, 1", City(city)))


def test_delegate_and_cost() -> None:
    """Делегат повертає місто, тариф залежить від нього."""
    customer = make_customer("Львів")
    assert customer.city_name() == "Львів"
    assert Shipping().cost(customer) == 90
    assert Shipping().cost(make_customer("київ")) == 50


def test_any_object_with_city_name() -> None:
    """Shipping працює з будь-яким об'єктом, що має city_name()."""

    class Warehouse:
        """Не клієнт, але має city_name()."""

        def city_name(self) -> str:
            """Назва міста."""
            return "Київ"

    assert Shipping(home_cost=0).cost(Warehouse()) == 0


def test_invalid_data() -> None:
    """Некоректні дані."""
    with pytest.raises(ValueError):
        City(" ")
    with pytest.raises(ValueError):
        Shipping(other_cost=-1)
    with pytest.raises(AttributeError):
        Shipping().cost(object())
