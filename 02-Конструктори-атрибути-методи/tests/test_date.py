import pytest

from project.date import Date


def test_from_string_and_str():
    d = Date.from_string("2024-03-05")
    assert (d.year, d.month, d.day) == (2024, 3, 5)
    assert str(d) == "2024-03-05"


def test_leap_and_days():
    assert Date.is_leap(2000) and Date.is_leap(2024)
    assert not Date.is_leap(1900) and not Date.is_leap(2023)
    assert Date(2024, 2, 1).days_in_month() == 29
    assert Date(2023, 2, 1).days_in_month() == 28
    assert Date(2023, 4, 30).days_in_month() == 30


def test_invalid():
    with pytest.raises(ValueError):
        Date(2023, 2, 29)
    with pytest.raises(ValueError):
        Date(2023, 13, 1)
    with pytest.raises(ValueError):
        Date.from_string("2023/01/01")
    with pytest.raises(ValueError):
        Date.from_string("2023-1-x")
    with pytest.raises(TypeError):
        Date("2023", 1, 1)
