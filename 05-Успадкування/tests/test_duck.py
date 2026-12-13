"""Тести задачі 5.7."""

import pytest

from project.task_5_7.duck import Duck
from project.task_5_7.flyer import Flyer
from project.task_5_7.mover import Mover
from project.task_5_7.swimmer import Swimmer
from project.task_5_7.walker import Walker


def test_move_collects_all() -> None:
    """super() проходить увесь ланцюжок."""
    assert Duck("Д").move() == ["літає", "плаває", "ходить"]
    assert Swimmer("С").move() == ["плаває"]


def test_mro_and_types() -> None:
    """Порядок MRO та перевірки типів."""
    assert Duck.mro_names() == ["Duck", "Flyer", "Swimmer", "Walker", "Mover", "object"]
    duck = Duck("Д")
    assert all(isinstance(duck, cls) for cls in (Flyer, Swimmer, Walker, Mover))


def test_independent_state() -> None:
    """Журнали різних качок незалежні; спочатку порожні."""
    first, second = Duck("A"), Duck("B")
    first.move()
    assert len(first.history) == 3
    assert second.history == []


def test_invalid_name() -> None:
    """Некоректне ім'я відхиляється."""
    with pytest.raises(ValueError):
        Duck("")
    with pytest.raises(TypeError):
        Duck(None)  # type: ignore[arg-type]
