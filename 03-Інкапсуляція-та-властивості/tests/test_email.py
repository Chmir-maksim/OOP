"""Тести для Email."""
import pytest

from project.email import Email


def test_user_and_domain():
    """Звичайний випадок."""
    e = Email("ivan@example.com")
    assert e.user == "ivan"
    assert e.domain == "example.com"


def test_minimal_valid():
    """Межа: найкоротша допустима адреса."""
    assert Email("a@b.c").domain == "b.c"


@pytest.mark.parametrize(
    "bad", ["", "no-at.com", "a@@b.com", "@b.com", "a@", "a@nodot", "a@.com", "a@b."]
)
def test_invalid(bad):
    """Некоректні адреси дають ValueError."""
    with pytest.raises(ValueError):
        Email(bad)


def test_read_only_parts():
    """user і domain лише для читання."""
    e = Email("a@b.c")
    with pytest.raises(AttributeError):
        e.user = "x"
    with pytest.raises(AttributeError):
        e.domain = "x.y"
