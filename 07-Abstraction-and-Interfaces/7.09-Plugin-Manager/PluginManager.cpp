from abc import ABC, abstractmethod


class Plugin(ABC):
    @property
    @abstractmethod
    def name(self):
        pass

    @abstractmethod
    def run(self, data):
        pass


class UpperPlugin(Plugin):
    @property
    def name(self):
        return "UpperPlugin"

    def run(self, data):
        return data.upper()


class ReversePlugin(Plugin):
    @property
    def name(self):
        return "ReversePlugin"

    def run(self, data):
        return data[::-1]


class PluginManager:
    def __init__(self):
        self.plugins = []

    def register(self, cls):
        if not isinstance(cls, type) or not issubclass(cls, Plugin):
            raise TypeError("Можна реєструвати тільки підкласи Plugin")

        self.plugins.append(cls())

    def run_all(self, data):
        for plugin in self.plugins:
            data = plugin.run(data)

        return data


manager = PluginManager()

manager.register(UpperPlugin)
manager.register(ReversePlugin)

result = manager.run_all("Привіт Python")

print("Результат:", result)
