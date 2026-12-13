import pytest

from project.version import Version


def test_numeric_comparison():
    assert Version("1.2.10") > Version("1.2.9")
    assert Version("2.0") > Version("1.99.99")
    assert Version("1.0") < Version("1.0.1")
    assert Version("1.2") <= Version("1.2")


def test_equality_hash_sorted():
    assert Version("1.2") == Version("1.2.0")
    assert hash(Version("1.2")) == hash(Version("1.2.0"))
    versions = [Version("1.10"), Version("1.2"), Version("1.9.1")]
    assert [str(v) for v in sorted(versions)] == ["1.2", "1.9.1", "1.10"]
    assert len({Version("1.0"), Version("1.0.0")}) == 1


def test_str_repr():
    assert str(Version("1.2.10")) == "1.2.10"
    assert repr(Version("1.2.10")) == "Version('1.2.10')"
    assert Version("007").parts == (7,)


@pytest.mark.parametrize("bad", ["", "1..2", "a.b", "1.-2", "1.2."])
def test_invalid_strings(bad):
    with pytest.raises(ValueError):
        Version(bad)


def test_incompatible_types():
    with pytest.raises(TypeError):
        Version(1.2)
    v = Version("1.0")
    assert v.__lt__("1.1") is NotImplemented
    assert v != "1.0"
    with pytest.raises(TypeError):
        v < "1.1"
