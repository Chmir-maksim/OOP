import pytest

from project.ticket import Ticket


@pytest.fixture(autouse=True)
def reset_counter():
    Ticket.reset()


def test_ids_increase():
    a, b, c = Ticket(), Ticket(), Ticket()
    assert (a.id, b.id, c.id) == (1, 2, 3)


def test_created():
    assert Ticket.created() == 0
    Ticket("A"); Ticket("B")
    assert Ticket.created() == 2


def test_failed_creation_does_not_consume_id():
    with pytest.raises(TypeError):
        Ticket(123)
    assert Ticket.created() == 0
    assert Ticket().id == 1


def test_ids_are_unique_per_object():
    a, b = Ticket("x"), Ticket("x")
    assert a.id != b.id
