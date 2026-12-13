"""Тести задачі 6.9."""

import pytest

from project.task_6_9.elements import BulletList, Heading, Paragraph
from project.task_6_9.html_document import Html
from project.task_6_9.markdown import Markdown
from project.task_6_9.plain_text import PlainText

ELEMENTS = [Heading("Тема"), Paragraph("Текст"), BulletList(["a", "b"])]


@pytest.mark.parametrize(
    "document, expected",
    [
        (PlainText(), "ТЕМА\n\nТекст\n\n• a\n• b"),
        (Markdown(), "# Тема\n\nТекст\n\n- a\n- b"),
        (Html(), "<h1>Тема</h1>\n<p>Текст</p>\n<ul><li>a</li><li>b</li></ul>"),
    ],
)
def test_render(document, expected: str) -> None:
    """Ті самі елементи виводяться в різних форматах."""
    assert document.render(ELEMENTS) == expected


def test_empty_and_escape() -> None:
    """Порожній документ та екранування HTML."""
    assert Html().render([]) == ""
    assert Html().render([Paragraph("<b>&")]) == "<p>&lt;b&gt;&amp;</p>"
    assert Markdown().render([Heading("x", 6)]) == "###### x"


def test_bad_data() -> None:
    """Некоректні елементи."""
    with pytest.raises(ValueError):
        Heading("x", 7)
    with pytest.raises(ValueError):
        BulletList([])
    with pytest.raises(TypeError):
        Paragraph(1)
    with pytest.raises(TypeError):
        PlainText().render(["рядок"])
