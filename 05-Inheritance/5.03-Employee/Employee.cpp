class Employee:
    def __init__(self, name, coefficient):
        self.name = name
        self.coefficient = coefficient

    def pay(self):
        return 10000 * self.coefficient


class Manager(Employee):
    def __init__(self, name, coefficient, bonus):
        super().__init__(name, coefficient)
        self.bonus = bonus

    def pay(self):
        return super().pay() + self.bonus


class Developer(Employee):
    def __init__(self, name, coefficient, level):
        super().__init__(name, coefficient)
        self.level = level

    def pay(self):
        return super().pay() + self.level * 2000


def total_payroll(employees):
    return sum(employee.pay() for employee in employees)


employees = [
    Manager("Максим", 1.5, 5000),
    Developer("Олександр", 1.2, 3),
    Developer("Андрій", 1.0, 2)
]

for employee in employees:
    print(employee.name, employee.pay(), "грн")

print("Загальна зарплата:", total_payroll(employees), "грн")
