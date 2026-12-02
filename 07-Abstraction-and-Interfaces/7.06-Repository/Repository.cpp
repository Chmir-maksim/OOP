from abc import ABC, abstractmethod


class Repository(ABC):
    @abstractmethod
    def add(self, entity):
        pass

    @abstractmethod
    def get(self, id):
        pass

    @abstractmethod
    def all(self):
        pass

    @abstractmethod
    def remove(self, id):
        pass


class Student:
    def __init__(self, id, name):
        self.id = id
        self.name = name

    def __repr__(self):
        return f"Student(id={self.id}, name='{self.name}')"


class InMemoryRepository(Repository):
    def __init__(self):
        self.students = {}

    def add(self, entity):
        if entity.id in self.students:
            raise ValueError("Такий ID вже існує")

        self.students[entity.id] = entity

    def get(self, id):
        if id not in self.students:
            raise KeyError(id)

        return self.students[id]

    def all(self):
        return list(self.students.values())

    def remove(self, id):
        if id not in self.students:
            raise KeyError(id)

        del self.students[id]


repository = InMemoryRepository()

repository.add(Student(1, "Максим"))
repository.add(Student(2, "Олександр"))

print(repository.get(1))
print(repository.all())

repository.remove(2)

print(repository.all())
