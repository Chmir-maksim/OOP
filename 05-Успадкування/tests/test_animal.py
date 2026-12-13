"""Тести задачі 5.1."""

import pytest

from project.task_5_1.animal import Animal
from project.task_5_1.cat import Cat
from project.task_5_1.cow import Cow
from project.task_5_1.dog import Dog


@pytest.mark.parametrize("cls, sound", [(Dog, "Гав"), (Cat, "Няв"), (Cow, "Му")])
def test_intro_uses_child_speak(cls: type[Animal], sound: str) -> None:
    """intro() використовує speak() нащадка."""
    animal = cls("Тест")
    assert isinstance(animal, Animal)
    assert animal.speak() == sound
    assert f"Я Тест. {sound}!" in animal.intro()


def test_boundaries() -> None:
    """Ім'я з одного символу та нульовий надій допустимі."""
    assert Cow("Я", 0).milk_per_day == 0
    assert "на вулиці" in Cat("К", indoor=False).intro()


def test_invalid_data() -> None:
    """Некоректні дані та абстрактний клас відхиляються."""
    with pytest.raises(ValueError):
        Dog("   ")
    with pytest.raises(TypeError):
        Cat(5)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        Cow("Зірка", -1)
    with pytest.raises(TypeError):
        Animal("Хтось")  # type: ignore[abstract]
