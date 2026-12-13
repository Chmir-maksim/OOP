"""Тести задачі 6.10."""

import pytest

from project.task_6_10.archer import Archer
from project.task_6_10.battle import battle
from project.task_6_10.mage import Mage
from project.task_6_10.warrior import Warrior


def test_mage_mana() -> None:
    """Без мани маг б'є слабо; мана кожного мага своя."""
    first, second = Mage("А", mana=10), Mage("Б", mana=10)
    assert [first.attack(), first.attack()] == [30, 2]
    assert first.mana == 0
    assert second.mana == 10


def test_archer_dice() -> None:
    """Кубик визначає промах."""
    rolls = iter([1, 2])
    archer = Archer("Л", dice=lambda: next(rolls))
    assert [archer.attack(), archer.attack()] == [0, 20]


@pytest.mark.parametrize("hp, rounds", [(0, 0), (1, 1), (65, 1), (66, 2)])
def test_battle_rounds(hp: int, rounds: int) -> None:
    """Межі раундів: за раунд команда завдає 65 шкоди."""
    team = [Warrior("В"), Mage("М"), Archer("Л", dice=lambda: 6)]
    assert battle(team, hp) == rounds


def test_battle_stops_after_kill() -> None:
    """Після знищення ворога маг не витрачає ману."""
    mage = Mage("М")
    assert battle([Warrior("В"), mage], 10) == 1
    assert mage.mana == 30


def test_bad_data() -> None:
    """Некоректні дані та команда, що завжди хибить."""
    with pytest.raises(ValueError):
        battle([], 10)
    with pytest.raises(ValueError):
        battle([Warrior("В")], -1)
    with pytest.raises(TypeError):
        battle([object()], 10)
    with pytest.raises(ValueError):
        battle([Archer("Л", dice=lambda: 1)], 10)
    with pytest.raises(ValueError):
        Archer("Л", dice=lambda: 7).attack()
    with pytest.raises(TypeError):
        Archer("Л", dice=6)
