// Старий датчик
class LegacySensor {
    read_fahrenheit() {
        return 86;
    }
}

// Старий журнал
class OldLogger {
    write_line(level, text) {
        console.log(`[${level}] ${text}`);
    }
}

// Адаптер датчика
class TemperatureSensor {
    constructor(sensor) {
        this.sensor = sensor;
    }

    celsius() {
        return (this.sensor.read_fahrenheit() - 32) * 5 / 9;
    }
}

// Адаптер журналу
class Logger {
    constructor(oldLogger) {
        this.oldLogger = oldLogger;
    }

    log(msg) {
        this.oldLogger.write_line("INFO", msg);
    }
}

// Перевірка
const sensor = new TemperatureSensor(new LegacySensor());
const logger = new Logger(new OldLogger());

console.log("Температура:", sensor.celsius(), "°C");

logger.log("Датчик успішно підключено");
