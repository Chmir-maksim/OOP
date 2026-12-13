import pytest

from project.student import Student


def test_average_best():
    s = Student("Іваненко", [80, 100])
    assert s.average() == 90 and s.best() == 100
    s.add_grade(60)
    assert s.average() == 80


def test_debt_boundary():
    s = Student("X", [60])
    assert not s.has_debt()
    s.add_grade(59)
    assert s.has_debt()


def test_empty_and_invalid():
    s = Student("X")
    assert s.average() == 0.0 and s.best() is None and not s.has_debt()
    with pytest.raises(ValueError):
        s.add_grade(101)
    with pytest.raises(ValueError):
        s.add_grade(-1)
    with pytest.raises(TypeError):
        s.add_grade("90")
    with pytest.raises(ValueError):
        Student(" ")


def test_independent_grades():
    a, b = Student("A"), Student("B")
    a.add_grade(50)
    assert b.grades == []
