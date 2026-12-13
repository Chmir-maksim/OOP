"""Тести задачі 6.3."""

import pytest

from project.task_6_3.chorus import chorus
from project.task_6_3.duck import Duck
from project.task_6_3.person import Person
from project.task_6_3.robot import Robot


def test_chorus_skips_silent() -> None:
    """Цитати збираються по порядку, об'єкти без quote пропускаються."""
    objs = [Duck(), 42, Robot(0), None, Person("Ада")]
    assert chorus(objs) == ["Кря-кря!", "Робот №0: «Біп-буп»", "Ада: «Я мислю, отже існую»"]


def test_empty_and_non_callable() -> None:
    """Порожній список і атрибут quote, що не є методом."""

    class Sign:
        """Табличка з текстовим атрибутом quote."""

        quote = "не метод"

    assert chorus([]) == []
    assert chorus([Sign()]) == []


def test_bad_data() -> None:
    """Некоректні дані викликають винятки."""
    with pytest.raises(ValueError):
        Person(" ")
    with pytest.raises(ValueError):
        Robot(-1)
    with pytest.raises(TypeError):
        chorus(5)
