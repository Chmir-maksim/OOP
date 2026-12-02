class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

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
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if not 0 <= value <= 150:
            raise ValueError("Вік повинен бути від 0 до 150")
        self._age = value

    @property
    def is_adult(self):
        return self._age >= 18


person = Person(" Максим ", 20)

print(person.name)
print(person.age)
print(person.is_adult)
