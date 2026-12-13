from project.counter import Counter


def test_increment_and_value():
    c = Counter()
    assert c.value() == 0
    c.increment(); c.increment()
    assert c.value() == 2


def test_decrement_not_below_zero():
    c = Counter()
    c.decrement()
    assert c.value() == 0
    c.increment(); c.decrement(); c.decrement()
    assert c.value() == 0


def test_reset_and_independence():
    a, b = Counter(), Counter()
    a.increment(); b.increment(); b.increment()
    a.reset()
    assert a.value() == 0 and b.value() == 2
