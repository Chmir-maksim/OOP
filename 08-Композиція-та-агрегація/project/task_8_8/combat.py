"""Бойова взаємодія сутностей (залежність від компонентів)."""

from project.task_8_8.attacker import Attacker
from project.task_8_8.entity import Entity
from project.task_8_8.health import Health


def attack(a: Entity, b: Entity) -> int:
    """Атакувати b сутністю a та повернути залишок здоров'я b."""
    if not isinstance(a, Entity) or not isinstance(b, Entity):
        raise TypeError("Учасники мають бути Entity")
    if not a.has(Attacker):
        raise TypeError(f"{a.name} не вміє атакувати")
    if not b.has(Health):
        raise TypeError(f"{b.name} не можна пошкодити")
    if a is b:
        raise ValueError("Сутність не може атакувати себе")
    if a.has(Health) and a.hp == 0:
        raise RuntimeError("Знищена сутність не може атакувати")
    if b.hp == 0:
        raise RuntimeError("Ціль уже знищена")
    b._take_damage(a.damage)
    return b.hp
