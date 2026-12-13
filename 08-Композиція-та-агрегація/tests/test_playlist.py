"""Тести задачі 8.10."""

import pytest

from project.task_8_10.playlist import Playlist


def make() -> Playlist:
    """Список з однією піснею."""
    playlist = Playlist("Мікс")
    playlist.add_song("Старт", "Гурт", 180)
    return playlist


def test_shallow_copy_changes_original() -> None:
    """Зміна назви в поверхневій копії видна в оригіналі."""
    original = make()
    clone = original.shallow_copy()
    clone.songs()[0].title = "Нова"
    assert original.songs()[0].title == "Нова"
    assert clone.songs()[0] is original.songs()[0]


def test_deep_copy_is_independent() -> None:
    """Зміна назви в глибокій копії не зачіпає оригінал."""
    original = make()
    clone = original.deep_copy()
    clone.songs()[0].title = "Нова"
    assert original.songs()[0].title == "Старт"
    assert clone.songs()[0] is not original.songs()[0]


@pytest.mark.parametrize("method", ["shallow_copy", "deep_copy"])
def test_copy_has_own_list(method: str) -> None:
    """Додавання в копію не змінює склад оригіналу."""
    original = make()
    clone = getattr(original, method)()
    clone.add_song("Ще", "Гурт", 1)
    assert len(original.songs()) == 1 and len(clone.songs()) == 2


def test_empty_and_invalid_data() -> None:
    """Порожній список і некоректні дані."""
    empty = Playlist("Порожній")
    assert empty.deep_copy().songs() == () and empty.shallow_copy().songs() == ()
    with pytest.raises(ValueError):
        empty.add_song("", "Гурт", 1)
    with pytest.raises(ValueError):
        empty.add_song("a", "Гурт", 0)
    with pytest.raises(TypeError):
        empty.add_song("a", "Гурт", "180")
    with pytest.raises(ValueError):
        Playlist(" ")
    assert empty.songs() == ()
    song = make().songs()[0]
    with pytest.raises(ValueError):
        song.title = ""
    assert song.title == "Старт"
