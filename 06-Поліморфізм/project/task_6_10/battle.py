"""Бій команди з ворогом."""

from collections.abc import Iterable

from project.task_6_10.character import Character, check_int

MAX_IDLE_ROUNDS = 1000


def battle(team: Iterable[Character], hp: int) -> int:
    """Скільки раундів потрібно команді, щоб знищити ворога з hp.

    За раунд кожен атакує один раз по черзі; атаки припиняються, щойно
    ворога знищено. ValueError, якщо команда порожня або MAX_IDLE_ROUNDS
    раундів поспіль не завдає шкоди.
    """
    check_int(hp, "HP ворога", 0)
    members = list(team)
    if not all(isinstance(member, Character) for member in members):
        raise TypeError("У команді можуть бути лише персонажі")
    if not members:
        raise ValueError("Команда порожня")

    rounds = 0
    idle = 0
    while hp > 0:
        rounds += 1
        before = hp
        for member in members:
            hp -= member.attack()
            if hp <= 0:
                break
        idle = idle + 1 if hp == before else 0
        if idle >= MAX_IDLE_ROUNDS:
            raise ValueError("Команда не завдає шкоди")
    return rounds
