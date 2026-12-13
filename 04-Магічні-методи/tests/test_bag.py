import pytest

from project.bag import Bag


def test_counts_len_contains():
    b = Bag(["a", "b", "a"])
    assert b["a"] == 2 and b["b"] == 1
    assert b["zzz"] == 0  # немає — 0
    assert len(b) == 3
    assert "a" in b and "zzz" not in b


def test_setitem_and_iteration():
    b = Bag()
    b["x"] = 3
    b["y"] = 1
    assert sorted(b) == ["x", "x", "x", "y"]  # з повторами
    b["x"] = 0
    assert "x" not in b and len(b) == 1
    assert len(Bag()) == 0 and list(Bag()) == []


def test_add_and_eq():
    a, b = Bag("aab"), Bag("bc")
    c = a + b
    assert c == Bag("aabbc")
    assert a == Bag("baa") and b == Bag("cb")  # операнди не змінились
    assert Bag("ab") != Bag("aab")
    assert Bag() == Bag([])


def test_str_repr():
    b = Bag(["a", "a"])
    assert str(b) == "Bag{'a': 2}"
    assert repr(b) == "Bag(['a', 'a'])"


def test_invalid():
    b = Bag()
    with pytest.raises(ValueError):
        b["a"] = -1
    with pytest.raises(TypeError):
        b["a"] = 1.5
    with pytest.raises(TypeError):
        Bag(5)
    with pytest.raises(TypeError):
        Bag([[1]])


def test_incompatible_types():
    b = Bag("a")
    assert b.__add__(["a"]) is NotImplemented
    assert b.__eq__("a") is NotImplemented
    with pytest.raises(TypeError):
        b + "a"
