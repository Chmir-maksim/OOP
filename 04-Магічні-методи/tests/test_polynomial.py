import pytest

from project.polynomial import Polynomial


def test_str_and_degree():
    p = Polynomial([1, 0, 2])
    assert str(p) == "1 + 2x^2"
    assert p.degree == 2
    assert str(Polynomial([-1, 1, -3])) == "-1 + x - 3x^2"
    assert repr(p) == "Polynomial([1, 0, 2])"


def test_add_mul_call():
    a = Polynomial([1, 2])      # 1 + 2x
    b = Polynomial([0, 1, 3])   # x + 3x^2
    assert a + b == Polynomial([1, 3, 3])
    assert a * b == Polynomial([0, 1, 5, 6])
    assert a * 2 == 2 * a == Polynomial([2, 4])
    assert a + 1 == Polynomial([2, 2])
    assert a(3) == 7
    assert a == Polynomial([1, 2])  # операнд не змінився


def test_edge_cases():
    zero = Polynomial([0, 0])
    assert str(zero) == "0"
    assert zero.degree == 0
    assert Polynomial([1, 2, 0, 0]).degree == 1  # старші нулі відкидаються
    assert Polynomial([5])(100) == 5
    assert Polynomial([1, 2]) + Polynomial([-1, -2]) == zero


def test_invalid():
    with pytest.raises(ValueError):
        Polynomial([])
    with pytest.raises(TypeError):
        Polynomial([1, "a"])
    with pytest.raises(TypeError):
        Polynomial(5)
    with pytest.raises(TypeError):
        Polynomial([1])("x")


def test_incompatible_types():
    p = Polynomial([1])
    assert p.__add__("x") is NotImplemented
    assert p.__mul__(None) is NotImplemented
    assert p != "x"
