"""Пошук людей за типом."""

from collections.abc import Iterable

from project.task_5_6.person import Person
from project.task_5_6.student import Student


def find_students(people: Iterable[Person]) -> list[Student]:
    """Повернути всіх студентів зі списку людей."""
    students: list[Student] = []
    for person in people:
        if not isinstance(person, Person):
            raise TypeError("У списку мають бути лише люди")
        if isinstance(person, Student):
            students.append(person)
    return students
