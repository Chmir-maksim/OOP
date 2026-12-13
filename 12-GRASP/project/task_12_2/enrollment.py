"""Запис студента на курс (задача 12.2)."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Enrollment:
    """Незмінний факт запису студента на курс.

    GRASP: High Cohesion. Клас лише описує один запис; створює його Course
    (принцип Creator), бо саме курс агрегує записи.
    """

    student: str
    course_title: str
