class Person:
    def __init__(self, surname, age):
        self.surname = surname
        self.age = age

    def info(self):
        return f"Прізвище: {self.surname}, вік: {self.age}"


class Student(Person):
    def __init__(self, surname, age, group):
        super().__init__(surname, age)
        self.group = group

    def info(self):
        return super().info() + f", група: {self.group}"


class Teacher(Person):
    def __init__(self, surname, age, department):
        super().__init__(surname, age)
        self.department = department

    def info(self):
        return super().info() + f", відділ: {self.department}"


def get_students(people):
    return [person for person in people if isinstance(person, Student)]


people = [
    Student("Чмир", 19, "11-кн"),
    Teacher("Петренко", 40, "Інформатика"),
    Student("Іваненко", 18, "11-кн")
]

for person in people:
    print(person.info())

print("\nСписок студентів:")

for student in get_students(people):
    print(student.info())
