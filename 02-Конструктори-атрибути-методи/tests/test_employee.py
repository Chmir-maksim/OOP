import pytest

from project.employee import Employee


@pytest.fixture(autouse=True)
def reset_count():
    Employee.count = 0


def test_default_salary_and_count():
    a, b = Employee("A"), Employee("B", 500)
    assert a.salary == 10000 and b.salary == 500
    assert Employee.count == 2


def test_raise_salary():
    e = Employee("A", 1000)
    assert e.raise_salary(10) == pytest.approx(1100)
    assert e.raise_salary(0) == pytest.approx(1100)


def test_invalid_does_not_count():
    with pytest.raises(ValueError):
        Employee("")
    with pytest.raises(ValueError):
        Employee("A", -1)
    with pytest.raises(TypeError):
        Employee("A", "много")
    assert Employee.count == 0
    with pytest.raises(ValueError):
        Employee("A").raise_salary(-5)
