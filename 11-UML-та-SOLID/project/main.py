"""Демонстрація: python -m project.main"""

from project.task_11_1.book import Book
from project.task_11_1.library import Library
from project.task_11_1.member import Member
from project.task_11_4.export import export
from project.task_11_4.formatters import CsvFormatter
from project.task_11_4.report_data import ReportData
from project.task_11_4.savers import MemorySaver
from project.task_11_5.employee_discount import EmployeeDiscount
from project.task_11_5.price import price
from project.task_11_6.rectangle import Rectangle
from project.task_11_6.stretch import stretch
from project.task_11_7.old_printer import OldPrinter
from project.task_11_7.print_job import run_print_job
from project.task_11_8.fakes import FakeNotifier, InMemoryRepository
from project.task_11_8.order import Order
from project.task_11_8.order_service import OrderService
from project.task_11_9.employee import Employee
from project.task_11_9.payroll import Payroll
from project.task_11_9.payslip_formatter import TextPayslipFormatter
from project.task_11_9.repository import InMemoryEmployeeRepository
from project.task_11_9.salary_strategy import DeveloperSalary


def main() -> None:
    """Коротко показує роботу задач."""
    library, reader = Library(), Member("Оля")
    library.add_book(Book("Кобзар", "Тарас Шевченко"))
    library.register(reader)
    print("11.1:", library.lend(reader, "Кобзар").book.title, "видано")
    print("11.4:", export(ReportData([1, 2, 3]), CsvFormatter(), MemorySaver(), "r.csv"))
    print("11.5:", price(EmployeeDiscount(), 100))
    print("11.6:", stretch(Rectangle(1, 1)).area())
    print("11.7:", run_print_job(OldPrinter()))
    notifier = FakeNotifier()
    OrderService(InMemoryRepository(), notifier).place(Order("A-1", "a@example.com", 50))
    print("11.8:", notifier.sent[0][1])
    payroll = Payroll({"developer": DeveloperSalary()}, InMemoryEmployeeRepository(), TextPayslipFormatter())
    print("11.9:", payroll.process(Employee("Ігор", "developer", 1000)))


if __name__ == "__main__":
    main()
