"""Демонстрація задач 12.1-12.10. Запуск: python -m project.main"""

from project.task_12_1.order import Order
from project.task_12_1.order_line import OrderLine
from project.task_12_1.product import Product
from project.task_12_2.course import Course
from project.task_12_3.todo_controller import TodoController
from project.task_12_3.todo_list import TodoList
from project.task_12_3.ui import run_ui
from project.task_12_4.address import Address
from project.task_12_4.city import City
from project.task_12_4.customer import Customer
from project.task_12_4.shipping import Shipping
from project.task_12_5.calendar_tools import Calendar
from project.task_12_5.stats import Stats
from project.task_12_5.text_tools import TextTools
from project.task_12_6.adult import Adult
from project.task_12_6.child import Child
from project.task_12_6.group import Group
from project.task_12_6.senior import Senior
from project.task_12_6.total import total
from project.task_12_7.invoice import Invoice
from project.task_12_7.invoice_repository import InvoiceRepository
from project.task_12_8.chat_room import ChatRoom
from project.task_12_8.chat_user import ChatUser
from project.task_12_9.cached_rates import CachedRates
from project.task_12_9.fixed_rates import FixedRates
from project.task_12_9.money import Money
from project.task_12_10.booking_controller import BookingController
from project.task_12_10.booking_repository import BookingRepository
from project.task_12_10.session import Session


def main() -> None:
    """Показати роботу кожної задачі."""
    order = Order(discount_pct=10)
    order.add_line(OrderLine(Product("Книга", 200), 2))
    print("12.1:", order.total())

    course = Course("ООП", 2)
    course.enroll("Оля")
    print("12.2:", course.students())

    controller = TodoController(TodoList())
    print("12.3:", run_ui(controller, ["add купити хліб", "done 1", "list"]))

    customer = Customer("Іван", Address("Хрещатик, 1", City("Київ")))
    print("12.4:", Shipping().cost(customer))

    print(
        "12.5:",
        Stats.median([3, 1, 2]),
        TextTools.slugify("Привіт, світ!"),
        Calendar.days_in_month(2028, 2),
    )

    print("12.6:", total([Adult(), Child(), Senior(), Group(5)], 100))

    invoices = InvoiceRepository()
    invoices.save(Invoice("A-1", 100))
    invoices.save(Invoice("A-1", 150))
    print("12.7:", invoices.total_amount())

    room = ChatRoom()
    olia, ivan = ChatUser("Оля"), ChatUser("Іван")
    olia.join(room)
    ivan.join(room)
    olia.say("Привіт")
    print("12.8:", ivan.inbox())

    rates = CachedRates(FixedRates({("USD", "UAH"): 40.0}))
    Money(10, "USD").convert("UAH", rates)
    print("12.9:", Money(5, "USD").convert("UAH", rates), rates.source_calls)

    booking = BookingController(
        {"s1": Session("Дюна", 150, 10, vip_seats=(9, 10))}, BookingRepository()
    )
    print("12.10:", booking.book("s1", 10), booking.book("s1", 10))


if __name__ == "__main__":
    main()
