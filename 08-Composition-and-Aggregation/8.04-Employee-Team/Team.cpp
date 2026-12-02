class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        self.teams = []


class Team:
    def __init__(self, name):
        self.name = name
        self.members = []

    def add_member(self, employee):
        if employee not in self.members:
            self.members.append(employee)
            employee.teams.append(self)

    def remove_member(self, employee):
        if employee in self.members:
            self.members.remove(employee)
            employee.teams.remove(self)

    def total_salary(self):
        return sum(employee.salary for employee in self.members)


employee1 = Employee("Максим", 20000)
employee2 = Employee("Олександр", 25000)
employee3 = Employee("Андрій", 18000)

team1 = Team("Розробка")
team2 = Team("Тестування")

team1.add_member(employee1)
team1.add_member(employee2)

team2.add_member(employee1)
team2.add_member(employee3)

print("Команда:", team1.name)
print("Зарплати:", team1.total_salary(), "грн")

print("Команда:", team2.name)
print("Зарплати:", team2.total_salary(), "грн")

print("Команди Максима:", [team.name for team in employee1.teams])

team1.remove_member(employee1)

print("Після видалення:")
print([team.name for team in employee1.teams])
