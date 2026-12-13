"""Тести задачі 8.4."""

import pytest

from project.task_8_4.employee import Employee
from project.task_8_4.team import Team


def test_many_to_many() -> None:
    """Обидва боки зв'язку узгоджені."""
    worker = Employee("Іван", 100)
    first, second = Team("A"), Team("B")
    first.add_member(worker)
    second.add_member(worker)
    assert worker.teams() == (first, second)
    first.remove_member(worker)
    assert first.members() == () and worker.teams() == (second,)


def test_total_salary_and_empty_team() -> None:
    """Сума зарплат; порожня команда дає нуль."""
    team = Team("A")
    assert team.total_salary() == 0
    team.add_member(Employee("Іван", 100))
    team.add_member(Employee("Ольга", 0))
    assert team.total_salary() == 100


def test_invalid_operations_keep_state() -> None:
    """Повторне додавання та видалення чужого не псують зв'язок."""
    team, worker = Team("A"), Employee("Іван", 100)
    with pytest.raises(ValueError):
        team.remove_member(worker)
    team.add_member(worker)
    with pytest.raises(ValueError):
        team.add_member(worker)
    with pytest.raises(TypeError):
        team.add_member("Іван")
    assert team.members() == (worker,) and worker.teams() == (team,)
    with pytest.raises(ValueError):
        Employee("Іван", -1)
    with pytest.raises(TypeError):
        Employee("Іван", "100")
    with pytest.raises(ValueError):
        Team("")


def test_read_only_and_independent_lifetime() -> None:
    """Кортежі не дають змінити стан; працівник переживає команду."""
    worker = Employee("Іван", 100)
    team = Team("A")
    team.add_member(worker)
    assert isinstance(team.members(), tuple) and isinstance(worker.teams(), tuple)
    team.remove_member(worker)
    del team
    assert worker.name == "Іван" and worker.teams() == ()
