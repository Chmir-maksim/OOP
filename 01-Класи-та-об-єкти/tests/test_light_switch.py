import pytest

from project.light_switch import LightSwitch


def test_toggle():
    s = LightSwitch()
    assert not s.is_on()
    s.toggle()
    assert s.is_on()
    s.toggle()
    assert not s.is_on()


def test_switch_counter_and_independence():
    a, b = LightSwitch(), LightSwitch(True)
    a.toggle(); a.toggle(); a.toggle()
    assert a.switches() == 3 and b.switches() == 0 and b.is_on()


def test_invalid():
    with pytest.raises(TypeError):
        LightSwitch("on")
