"""Задача 2.3: дата."""


class Date:
    """Дата за григоріанським календарем: рік, місяць, день."""

    _DAYS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)

    def __init__(self, year: int, month: int, day: int) -> None:
        """Створює дату з перевіркою коректності."""
        for name, v in (("year", year), ("month", month), ("day", day)):
            if isinstance(v, bool) or not isinstance(v, int):
                raise TypeError(f"{name} має бути цілим числом")
        if year < 1:
            raise ValueError("year має бути >= 1")
        if not 1 <= month <= 12:
            raise ValueError("month має бути в межах 1..12")
        self.year: int = year
        self.month: int = month
        if not 1 <= day <= self.days_in_month():
            raise ValueError("некоректний день для цього місяця")
        self.day: int = day

    @classmethod
    def from_string(cls, s: str) -> "Date":
        """Створює дату з рядка «РРРР-ММ-ДД»."""
        if not isinstance(s, str):
            raise TypeError("s має бути рядком")
        parts = s.split("-")
        if len(parts) != 3 or not all(p.isdigit() for p in parts):
            raise ValueError("очікується формат РРРР-ММ-ДД")
        return cls(*(int(p) for p in parts))

    @staticmethod
    def is_leap(year: int) -> bool:
        """Чи є рік високосним."""
        if isinstance(year, bool) or not isinstance(year, int):
            raise TypeError("year має бути цілим числом")
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    def days_in_month(self) -> int:
        """Кількість днів у місяці цієї дати."""
        if self.month == 2 and Date.is_leap(self.year):
            return 29
        return self._DAYS[self.month - 1]

    def __str__(self) -> str:
        return f"{self.year:04d}-{self.month:02d}-{self.day:02d}"
