"""Тести задачі 6.7."""

import pytest

from project.task_6_7.media_queue import MediaQueue
from project.task_6_7.podcast import Podcast
from project.task_6_7.song import Song
from project.task_6_7.video import Video


def test_queue() -> None:
    """Різні медіа відтворюються по черзі."""
    queue = MediaQueue()
    for media in (Song("А", 100), Podcast("Б", 200), Video("В", 300)):
        queue.add(media)
    assert queue.total_duration() == 600
    assert queue.play_all() == [
        "Грає пісня «А»",
        "Звучить подкаст «Б»",
        "Показується відео «В»",
    ]


def test_empty_and_independent() -> None:
    """Порожня черга; черги не ділять стан."""
    first, second = MediaQueue(), MediaQueue()
    first.add(Song("А", 1))
    assert second.total_duration() == 0
    assert second.play_all() == []


def test_bad_data() -> None:
    """Некоректні дані."""
    with pytest.raises(ValueError):
        Song("А", 0)
    with pytest.raises(ValueError):
        Video(" ", 5)
    with pytest.raises(TypeError):
        Podcast("Б", 1.5)
    with pytest.raises(TypeError):
        MediaQueue().add("пісня")
