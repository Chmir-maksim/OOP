from typing import Protocol


class Drawable(Protocol):
    def draw(self):
        ...


class Circle:
    def draw(self):
        return "Малюємо коло"


class Label:
    def draw(self):
        return "Малюємо текст"


class Person:
    def speak(self):
        return "Людина говорить"


def render_all(items):
    for item in items:
        if callable(getattr(item, "draw", None)):
            print(item.draw())


objects = [
    Circle(),
    Label(),
    Person()
]

render_all(objects)
