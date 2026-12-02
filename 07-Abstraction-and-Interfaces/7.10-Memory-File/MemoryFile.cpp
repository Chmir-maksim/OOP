from abc import ABC, abstractmethod


class Readable(ABC):
    @abstractmethod
    def read(self):
        pass


class Writable(ABC):
    @abstractmethod
    def write(self, text):
        pass


class MemoryFile(Readable, Writable):
    def __init__(self, text=""):
        self.text = text

    def read(self):
        return self.text

    def write(self, text):
        self.text = text


class ReadOnlyFile(Readable):
    def __init__(self, text):
        self.text = text

    def read(self):
        return self.text


def copy(src, dst):
    if not isinstance(src, Readable):
        raise TypeError("Джерело не підтримує читання")

    if not isinstance(dst, Writable):
        raise TypeError("Ціль не підтримує запис")

    dst.write(src.read())


source = ReadOnlyFile("Привіт! Це текст для копіювання.")
destination = MemoryFile()

copy(source, destination)

print("Джерело:", source.read())
print("Копія:", destination.read())
