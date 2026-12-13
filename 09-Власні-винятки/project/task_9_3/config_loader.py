"""Завантаження порту з конфігурації."""

from collections.abc import Mapping

from project.task_9_3.errors import ConfigError


def load_port(config: Mapping[str, object]) -> int:
    """Повернути порт 1..65535 з ключа 'port' або кинути ConfigError."""
    try:
        raw = config["port"]
    except KeyError as error:
        raise ConfigError("port", "ключ відсутній") from error

    # int() мовчки обрізав би дріб і прийняв би True як 1.
    if isinstance(raw, (bool, float)):
        raise ConfigError("port", "порт має бути цілим числом", raw)

    try:
        port = int(raw)  # type: ignore[call-overload]
    except (ValueError, TypeError) as error:
        raise ConfigError("port", "порт має бути цілим числом", raw) from error

    if not 1 <= port <= 65535:
        raise ConfigError("port", "порт поза межами 1..65535", port)
    return port
