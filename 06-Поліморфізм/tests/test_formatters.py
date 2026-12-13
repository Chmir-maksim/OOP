"""Тести задачі 6.5."""

import pytest

from project.task_6_5.censor_formatter import CensorFormatter
from project.task_6_5.pipeline import Pipeline
from project.task_6_5.reverse_formatter import ReverseFormatter
from project.task_6_5.trim_formatter import TrimFormatter
from project.task_6_5.upper_formatter import UpperFormatter


def test_pipeline_order() -> None:
    """Форматувальники застосовуються послідовно."""
    pipeline = Pipeline(
        [TrimFormatter(), CensorFormatter(["кіт"]), UpperFormatter(), ReverseFormatter()]
    )
    assert pipeline.format("  Кіт спить ") == "ЬТИПС ***"


def test_censor_whole_words() -> None:
    """Частини інших слів не цензуруються."""
    assert CensorFormatter(["кіт"]).format("КІТ і кітель") == "*** і кітель"


def test_empty() -> None:
    """Порожні рядок, конвеєр і список слів."""
    assert Pipeline([]).format("abc") == "abc"
    assert CensorFormatter([]).format("abc") == "abc"
    assert ReverseFormatter().format("") == ""


def test_bad_data() -> None:
    """Некоректні дані."""
    with pytest.raises(TypeError):
        UpperFormatter().format(5)
    with pytest.raises(TypeError):
        CensorFormatter("кіт")
    with pytest.raises(ValueError):
        CensorFormatter([""])
    with pytest.raises(TypeError):
        Pipeline([str.upper])
