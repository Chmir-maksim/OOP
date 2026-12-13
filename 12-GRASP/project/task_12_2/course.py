"""Курс (задача 12.2)."""

from project.task_12_2.enrollment import Enrollment


class Course:
    """Курс з обмеженою кількістю місць.

    GRASP: Creator. Курс містить записи та має всі дані для їх створення,
    тому саме він створює Enrollment і стежить за правилами запису.
    """

    def __init__(self, title: str, capacity: int) -> None:
        """Створити курс; місткість менша за 1 -> ValueError."""
        if capacity < 1:
            raise ValueError("Місткість має бути не меншою за 1")
        self._title = title
        self._capacity = capacity
        self._enrollments: list[Enrollment] = []

    def enroll(self, student: str) -> Enrollment:
        """Записати студента; дублікат чи переповнення -> ValueError."""
        if not student.strip():
            raise ValueError("Ім'я студента не може бути порожнім")
        if student in self.students():
            raise ValueError(f"Студента {student} вже записано")
        if len(self._enrollments) >= self._capacity:
            raise ValueError("На курсі немає вільних місць")
        enrollment = Enrollment(student, self._title)
        self._enrollments.append(enrollment)
        return enrollment

    def students(self) -> tuple[str, ...]:
        """Повернути кортеж імен записаних студентів."""
        return tuple(e.student for e in self._enrollments)
