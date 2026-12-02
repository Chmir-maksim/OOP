from abc import ABC, abstractmethod


class Storage(ABC):
    @abstractmethod
    def save(self, key, value):
        pass

    @abstractmethod
    def load(self, key):
        pass

    @abstractmethod
    def delete(self, key):
        pass

    @abstractmethod
    def keys(self):
        pass


class MemoryStorage(Storage):
    def __init__(self):
        self.data = {}

    def save(self, key, value):
        self.data[key] = value

    def load(self, key):
        if key not in self.data:
            raise KeyError(key)
        return self.data[key]

    def delete(self, key):
        if key not in self.data:
            raise KeyError(key)
        del self.data[key]

    def keys(self):
        return list(self.data.keys())


class CountingStorage(Storage):
    def __init__(self, storage):
        self.storage = storage
        self.operations = 0

    def save(self, key, value):
        self.operations += 1
        return self.storage.save(key, value)

    def load(self, key):
        self.operations += 1
        return self.storage.load(key)

    def delete(self, key):
        self.operations += 1
        return self.storage.delete(key)

    def keys(self):
        self.operations += 1
        return self.storage.keys()


def backup(src, dst):
    for key in src.keys():
        dst.save(key, src.load(key))


source = MemoryStorage()
source.save("name", "Максим")
source.save("age", 18)

destination = CountingStorage(MemoryStorage())

backup(source, destination)

print(destination.load("name"))
print(destination.keys())
print("Кількість операцій:", destination.operations)
