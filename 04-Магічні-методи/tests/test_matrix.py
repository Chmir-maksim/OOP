import pytest

from project.matrix import Matrix


def test_add_and_getitem():
    a = Matrix([[1, 2], [3, 4]])
    b = Matrix([[10, 20], [30, 40]])
    assert a + b == Matrix([[11, 22], [33, 44]])
    assert a[1, 0] == 3
    assert a == Matrix([[1, 2], [3, 4]])  # не змінилась


def test_multiplication():
    a = Matrix([[1, 2], [3, 4]])
    assert a * 2 == 2 * a == Matrix([[2, 4], [6, 8]])
    assert a * Matrix([[0, 1], [1, 0]]) == Matrix([[2, 1], [4, 3]])
    row = Matrix([[1, 2, 3]])
    col = Matrix([[1], [2], [3]])
    assert (row * col) == Matrix([[14]])
    assert (col * row).shape == (3, 3)


def test_str_repr():
    m = Matrix([[1, 2], [3, 4]])
    assert str(m) == "1 2\n3 4"
    assert repr(m) == "Matrix([[1, 2], [3, 4]])"


def test_size_mismatch():
    a = Matrix([[1, 2]])
    with pytest.raises(ValueError):
        a + Matrix([[1], [2]])
    with pytest.raises(ValueError):
        a * Matrix([[1, 2]])


def test_invalid_data():
    with pytest.raises(ValueError):
        Matrix([])
    with pytest.raises(ValueError):
        Matrix([[1, 2], [3]])
    with pytest.raises(TypeError):
        Matrix([["a"]])
    with pytest.raises(TypeError):
        Matrix(5)


def test_incompatible_types_and_index():
    m = Matrix([[1]])
    assert m.__add__(1) is NotImplemented
    assert m.__mul__("x") is NotImplemented
    assert m != 1
    with pytest.raises(TypeError):
        m[0]
    with pytest.raises(IndexError):
        m[5, 5]
