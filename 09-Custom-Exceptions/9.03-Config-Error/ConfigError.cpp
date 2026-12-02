class ConfigError(Exception):
    pass


def load_port(config):
    try:
        port = int(config["port"])
    except KeyError as error:
        raise ConfigError("У конфігурації відсутній порт") from error
    except ValueError as error:
        raise ConfigError("Порт повинен бути числом") from error

    if not 1 <= port <= 65535:
        raise ConfigError("Порт повинен бути від 1 до 65535")

    return port


configs = [
    {"port": "8080"},
    {},
    {"port": "abc"},
    {"port": "70000"}
]

for config in configs:
    try:
        print("Порт:", load_port(config))
    except ConfigError as error:
        print("Помилка:", error)
        print("Причина (__cause__):", repr(error.__cause__))
        print()
