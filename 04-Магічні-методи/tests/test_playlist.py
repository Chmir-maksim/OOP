import pytest

from project.playlist import Playlist


def test_container_protocol():
    p = Playlist("Mix", ["a", "b", "c"])
    assert len(p) == 3
    assert p[0] == "a" and p[-1] == "c"
    assert "b" in p and "z" not in p
    assert list(p) == ["a", "b", "c"]
    assert bool(p) is True


def test_slices():
    p = Playlist("Mix", ["a", "b", "c", "d"])
    s = p[1:3]
    assert isinstance(s, Playlist)
    assert list(s) == ["b", "c"]
    assert list(p[::-1]) == ["d", "c", "b", "a"]
    assert len(p) == 4  # оригінал не змінився


def test_add_and_iadd():
    a, b = Playlist("A", ["x"]), Playlist("B", ["y", "z"])
    c = a + b
    assert list(c) == ["x", "y", "z"] and c.name == "A + B"
    assert list(a) == ["x"] and list(b) == ["y", "z"]
    a += "w"
    assert list(a) == ["x", "w"]


def test_empty():
    p = Playlist("Empty")
    assert len(p) == 0 and not p
    assert list(p) == []
    assert str(p) == "Empty: "
    assert repr(p) == "Playlist('Empty', [])"


def test_invalid():
    with pytest.raises(ValueError):
        Playlist("  ")
    with pytest.raises(TypeError):
        Playlist(5)
    with pytest.raises(TypeError):
        Playlist("A", [1])
    with pytest.raises(ValueError):
        Playlist("A", [""])
    with pytest.raises(ValueError):
        p = Playlist("A")
        p += " "


def test_incompatible_types():
    p = Playlist("A")
    assert p.__add__(["x"]) is NotImplemented
    assert p.__iadd__(5) is NotImplemented
    with pytest.raises(TypeError):
        p += 5
    with pytest.raises(TypeError):
        p + "x"
