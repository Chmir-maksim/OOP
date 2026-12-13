"""Тести задачі 8.8."""

import pytest

from project.task_8_8.attacker import Attacker
from project.task_8_8.combat import attack
from project.task_8_8.entity import Entity
from project.task_8_8.health import Health
from project.task_8_8.mover import Mover
from project.task_8_8.units import Orc, Rock, Tower


@pytest.mark.parametrize(
    "unit, expected",
    [(Orc, (True, True, True)), (Tower, (True, False, True)), (Rock, (True, False, False))],
)
def test_components(unit: type[Entity], expected: tuple) -> None:
    """Кожен юніт має потрібний набір компонентів."""
    entity = unit()
    assert tuple(entity.has(c) for c in (Health, Mover, Attacker)) == expected


def test_attack_changes_only_target() -> None:
    """Атака зменшує здоров'я лише цілі."""
    orc, rock, other = Orc(), Rock(), Rock()
    assert attack(orc, rock) == 25
    assert orc.hp == 100 and other.hp == 50


def test_health_floor_and_dead_entities() -> None:
    """Здоров'я не падає нижче нуля; знищені не беруть участі."""
    tower, rock, orc = Tower(), Rock(), Orc()
    attack(orc, rock)
    assert attack(tower, rock) == 0
    with pytest.raises(RuntimeError):
        attack(tower, rock)
    for _ in range(3):
        attack(tower, orc)
    assert orc.hp == 0
    with pytest.raises(RuntimeError):
        attack(orc, tower)
    with pytest.raises(RuntimeError):
        orc.move(1)


def test_missing_components_and_invalid_data() -> None:
    """Відсутні компоненти та некоректні значення."""
    with pytest.raises(TypeError):
        attack(Rock(), Orc())
    with pytest.raises(TypeError):
        attack(Orc(), Entity("Привид"))
    with pytest.raises(TypeError):
        Tower().move(1)
    with pytest.raises(ValueError):
        Orc().move(5)
    with pytest.raises(ValueError):
        Entity("x", hp=0)
    orc = Orc()
    with pytest.raises(ValueError):
        attack(orc, orc)
    with pytest.raises(AttributeError):
        orc.hp = 999


def test_move() -> None:
    """Рух уперед і назад."""
    orc = Orc()
    orc.move(1)
    assert orc.position == 2
    orc.move(-1)
    assert orc.position == 0
