class Student:
    def __init__(self, student_id, name):
        self._id = student_id
        self.name = name
        self._grades = []

    @property
    def id(self):
        return self._id

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        value = value.strip()
        if not value:
            raise ValueError("Ім'я не може бути порожнім")
        self._name = value

    @property
    def grades(self):
        return tuple(self._grades)

    def add_grade(self, grade):
        if not 1 <= grade <= 12:
            raise ValueError("Оцінка повинна бути від 1 до 12")

        self._grades.append(grade)


student = Student(101, "Максим")

student.add_grade(10)
student.add_grade(11)
student.add_grade(12)

print(student.id)
print(student.name)
print(student.grades)
