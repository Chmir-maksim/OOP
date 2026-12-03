class AppConfig {
    static instance = null;

    constructor() {
        if (AppConfig.instance) {
            return AppConfig.instance;
        }

        this.settings = new Map();
        AppConfig.instance = this;
    }

    set(key, value) {
        this.settings.set(key, value);
    }

    get(key, defaultValue = null) {
        return this.settings.has(key)
            ? this.settings.get(key)
            : defaultValue;
    }

    reset() {
        this.settings.clear();
    }
}

// Перевірка
const config1 = new AppConfig();
const config2 = new AppConfig();

config1.set("theme", "dark");
config1.set("language", "uk");

console.log(config2.get("theme"));
console.log(config2.get("language"));

console.log("Один об'єкт:", config1 === config2);

config2.reset();

console.log("Після reset:", config1.get("theme", "default"));
