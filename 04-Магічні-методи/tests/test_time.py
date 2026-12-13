import pytest

from project.time import Time


def test_normalization_and_str():
    t = Time(1, 61, 61)
    assert (t.hours, t.minutes, t.seconds) == (2, 2, 1)
    assert str(t) == "02:02:01"
    assert str(Time()) == "00:00:00"
    assert repr(Time(0, 1, 5)) == "Time(0, 1, 5)"


def test_add_sub_not_below_zero():
    a, b = Time(0, 59, 30), Time(0, 0, 45)
    assert str(a + b) == "01:00:15"
    assert str(b - a) == "00:00:00"  # не нижче 0
    assert str(a - b) == "00:58:45"
    assert str(a) == "00:59:30"  # операнд не змінився


def test_comparison_and_hash():
    assert Time(0, 1, 0) == Time(0, 0, 60)
    assert Time(1) > Time(0, 59, 59)
    assert Time(0, 0, 1) <= Time(0, 0, 1)
    assert hash(Time(0, 1, 0)) == hash(Time(0, 0, 60))
    assert len({Time(0, 1), Time(0, 0, 60)}) == 1


def test_invalid():
    with pytest.raises(ValueError):
        Time(-1)
    with pytest.raises(TypeError):
        Time("1")
    with pytest.raises(TypeError):
        Time(1.5)


def test_incompatible_types():
    t = Time(1)
    assert t.__add__(5) is NotImplemented
    assert t.__lt__(5) is NotImplemented
    assert t != 3600
    with pytest.raises(TypeError):
        t - 1
