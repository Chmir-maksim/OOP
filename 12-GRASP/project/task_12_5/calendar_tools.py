"""Календарні обчислення (задача 12.5)."""


class Calendar:
    """Відповідає на запитання про григоріанський календар.

    GRASP: High Cohesion. Усі методи стосуються лише дат.
    """

    _DAYS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)

    @staticmethod
    def is_leap_year(year: int) -> bool:
        """Перевірити, чи рік високосний."""
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    @classmethod
    def days_in_month(cls, year: int, month: int) -> int:
        """Повернути кількість днів у місяці; місяць поза 1..12 -> ValueError."""
        if not 1 <= month <= 12:
            raise ValueError("Місяць має бути в межах від 1 до 12")
        leap_day = month == 2 and cls.is_leap_year(year)
        return cls._DAYS[month - 1] + leap_day
