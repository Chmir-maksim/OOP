"""Демонстрація задач 6.1-6.10. Запуск: python -m project.main."""

from project.task_6_1.circle import Circle
from project.task_6_1.rectangle import Rectangle
from project.task_6_1.shape_utils import largest as largest_shape
from project.task_6_1.shape_utils import sort_by_area, total_area
from project.task_6_1.triangle import Triangle
from project.task_6_2.broadcast import broadcast
from project.task_6_2.email_notifier import EmailNotifier
from project.task_6_2.push_notifier import PushNotifier
from project.task_6_2.sms_notifier import SmsNotifier
from project.task_6_3.chorus import chorus
from project.task_6_3.duck import Duck
from project.task_6_3.person import Person
from project.task_6_3.robot import Robot
from project.task_6_4.card import Card
from project.task_6_4.cheapest import cheapest
from project.task_6_4.crypto import Crypto
from project.task_6_4.paypal import PayPal
from project.task_6_5.censor_formatter import CensorFormatter
from project.task_6_5.pipeline import Pipeline
from project.task_6_5.reverse_formatter import ReverseFormatter
from project.task_6_5.trim_formatter import TrimFormatter
from project.task_6_5.upper_formatter import UpperFormatter
from project.task_6_6.calculator import Calculator
from project.task_6_6.describe import describe
from project.task_6_7.media_queue import MediaQueue
from project.task_6_7.podcast import Podcast
from project.task_6_7.song import Song
from project.task_6_7.video import Video
from project.task_6_8.box import Box
from project.task_6_8.largest import largest
from project.task_6_8.typed_list import TypedList
from project.task_6_9.elements import BulletList, Heading, Paragraph
from project.task_6_9.html_document import Html
from project.task_6_9.markdown import Markdown
from project.task_6_9.plain_text import PlainText
from project.task_6_10.archer import Archer
from project.task_6_10.battle import battle
from project.task_6_10.mage import Mage
from project.task_6_10.warrior import Warrior


def main() -> None:
    """Показати поліморфізм та незалежність стану об'єктів."""
    print("=== 6.1 Фігури ===")
    shapes = [Circle(1), Rectangle(3, 4), Triangle(3, 4, 5)]
    for shape in sort_by_area(shapes):
        print(f"{type(shape).__name__}: {shape.area():.2f}, P={shape.perimeter():.2f}")
    print(f"Разом: {total_area(shapes):.2f}")
    print(f"Найбільша: {type(largest_shape(shapes)).__name__}")

    print("\n=== 6.2 Сповіщення ===")
    email, sms, push = EmailNotifier(), SmsNotifier(), PushNotifier()
    for message in broadcast([email, sms, push], "Оля", "Зустріч перенесено на п'ятницю"):
        print(message)
    email.send("Ігор", "Тільки поштою")
    print(f"Історія: email — {len(email.history)}, sms — {len(sms.history)}")

    print("\n=== 6.3 Хор ===")
    for phrase in chorus([Duck(), Robot(7), "без quote", Person("Ада")]):
        print(phrase)

    print("\n=== 6.4 Платежі ===")
    methods = [Card(), PayPal(), Crypto()]
    for method in methods:
        charged, fee = method.pay(1000)
        print(f"{type(method).__name__}: списано {charged:.2f}, комісія {fee:.2f}")
    print(f"Найдешевший: {type(cheapest(methods, 1000)).__name__}")

    print("\n=== 6.5 Форматування ===")
    text = "  Кіт спить на кітелі  "
    steps = [TrimFormatter(), CensorFormatter(["кіт"]), UpperFormatter()]
    for formatter in (*steps, ReverseFormatter()):
        print(f"{type(formatter).__name__}: {formatter.format(text)!r}")
    print(f"Pipeline: {Pipeline(steps).format(text)!r}")

    print("\n=== 6.6 describe та Calculator ===")
    for value in (5, 2.5, "текст", [1, 2], {"a": 1}, None):
        print(describe(value))
    calculator = Calculator()
    print(calculator.add(1, 2, 3), calculator.add("полі", "морфізм"))

    print("\n=== 6.7 Черга медіа ===")
    queue, empty = MediaQueue(), MediaQueue()
    for media in (Song("Ранок", 200), Podcast("Python", 1800), Video("Урок", 600)):
        queue.add(media)
    for line in queue.play_all():
        print(line)
    print(f"Тривалість: {queue.total_duration()} с; друга черга: {empty.total_duration()} с")

    print("\n=== 6.8 Параметричний поліморфізм ===")
    print(largest([3, 9, 1]), largest(["яблуко", "груша"]), largest([Box(2), Box(7)]))
    print(largest(["ааа", "б"], key=len))
    numbers, words = TypedList(int, [1, 2]), TypedList(str)
    words.append("a")
    print(list(numbers), list(words))
    try:
        numbers.append("3")
    except TypeError as error:
        print(f"TypeError: {error}")

    print("\n=== 6.9 Документи ===")
    elements = [Heading("Звіт"), Paragraph("Підсумки тижня."), BulletList(["код", "тести"])]
    for document in (PlainText(), Markdown(), Html()):
        print(f"--- {type(document).__name__} ---")
        print(document.render(elements))

    print("\n=== 6.10 Бій ===")
    mage, spare = Mage("Мерлін"), Mage("Моргана")
    rolls = iter([1, 4, 5, 6] * 10)
    team = [Warrior("Конан"), mage, Archer("Леголас", dice=lambda: next(rolls))]
    print(f"Раундів: {battle(team, 250)}")
    print(f"Мана: {mage.name} — {mage.mana}, {spare.name} — {spare.mana}")


if __name__ == "__main__":
    main()
