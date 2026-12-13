import pytest

from project.complex_number import Complex


def test_basic_ops():
    a, b = Complex(1, 2), Complex(3, -1)
    assert a + b == Complex(4, 1)
    assert a - b == Complex(-2, 3)
    assert a * b == Complex(5, 5)
    assert a == Complex(1, 2)  # не змінився


def test_real_numbers_both_sides():
    c = Complex(1, 2)
    assert c + 2 == 2 + c == Complex(3, 2)
    assert c - 1 == Complex(0, 2)
    assert 5 - c == Complex(4, -2)
    assert c * 2 == 2 * c == Complex(2, 4)
    assert Complex(2, 0) == 2


def test_abs_conjugate_str():
    c = Complex(3, 4)
    assert abs(c) == 5
    assert c.conjugate() == Complex(3, -4)
    assert str(c) == "3 + 4i"
    assert str(c.conjugate()) == "3 - 4i"
    assert repr(c) == "Complex(3, 4)"
    assert hash(Complex(2, 0)) == hash(2)


def test_invalid():
    with pytest.raises(TypeError):
        Complex("1", 2)
    with pytest.raises(ValueError):
        Complex(float("nan"), 0)


def test_incompatible_types():
    c = Complex(1, 1)
    assert c.__add__("x") is NotImplemented
    assert c.__mul__(None) is NotImplemented
    assert c != "x"
    with pytest.raises(TypeError):
        c + "x"
