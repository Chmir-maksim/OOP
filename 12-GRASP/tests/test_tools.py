"""Тести задачі 12.5."""

import pytest

from project.task_12_5.calendar_tools import Calendar
from project.task_12_5.stats import Stats
from project.task_12_5.text_tools import TextTools


def test_stats() -> None:
    """Середнє та медіана."""
    assert Stats.mean([1, 2, 6]) == 3
    assert Stats.median([5, 1, 3]) == 3
    assert Stats.median([4, 1, 3, 2]) == 2.5


def test_text_tools() -> None:
    """slugify та кількість слів."""
    assert TextTools.slugify("  Привіт, Світ!  ") == "привіт-світ"
    assert TextTools.slugify("Об'єкт_1") == "обєкт-1"
    assert TextTools.word_count("раз  два\nтри") == 3
    assert TextTools.word_count("") == 0


@pytest.mark.parametrize(
    "year, leap", [(2024, True), (2026, False), (1900, False), (2000, True)]
)
def test_leap_year(year: int, leap: bool) -> None:
    """Високосні роки, включно з віковими."""
    assert Calendar.is_leap_year(year) is leap


def test_days_in_month() -> None:
    """Кількість днів у місяці."""
    assert Calendar.days_in_month(2024, 2) == 29
    assert Calendar.days_in_month(2026, 2) == 28
    assert Calendar.days_in_month(2026, 12) == 31


def test_invalid_data() -> None:
    """Порожні вибірки та хибний місяць."""
    with pytest.raises(ValueError):
        Stats.mean([])
    with pytest.raises(ValueError):
        Stats.median([])
    with pytest.raises(ValueError):
        Calendar.days_in_month(2026, 13)


@pytest.mark.parametrize("cls", [Stats, TextTools, Calendar])
def test_description_has_no_conjunction(cls: type) -> None:
    """Опис класу - одне речення без «і»."""
    summary = (cls.__doc__ or "").splitlines()[0]
    assert summary.count(".") == 1
    assert not {"і", "й", "та"} & set(summary.lower().rstrip(".").split())
