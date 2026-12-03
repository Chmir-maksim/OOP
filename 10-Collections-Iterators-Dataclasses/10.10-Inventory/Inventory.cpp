class Inventory {
    constructor() {
        this.data = new Map();
    }

    set(sku, quantity) {
        if (!Number.isInteger(quantity) || quantity < 0) {
            throw new Error(
                "Кількість повинна бути невід'ємним цілим числом"
            );
        }

        this.data.set(sku, quantity);
    }

    get(sku) {
        return this.data.get(sku);
    }

    has(sku) {
        return this.data.has(sku);
    }

    delete(sku) {
        return this.data.delete(sku);
    }

    get size() {
        return this.data.size;
    }

    total() {
        let sum = 0;

        for (let quantity of this.data.values()) {
            sum += quantity;
        }

        return sum;
    }

    getOrDefault(sku, defaultValue = null) {
        return this.data.has(sku)
            ? this.data.get(sku)
            : defaultValue;
    }

    pop(sku) {
        if (!this.data.has(sku)) {
            throw new Error("Товар не знайдено");
        }

        let value = this.data.get(sku);
        this.data.delete(sku);

        return value;
    }

    update(items) {
        for (let [sku, quantity] of items) {
            this.set(sku, quantity);
        }
    }

    items() {
        return [...this.data.entries()];
    }
}

let inventory = new Inventory();

inventory.set("A001", 10);
inventory.set("A002", 20);
inventory.set("A003", 15);

console.log("Усі товари:", inventory.items());

console.log("Кількість A001:", inventory.get("A001"));

console.log("Чи є A002:", inventory.has("A002"));

console.log("Загальна кількість:", inventory.total());

// Update
inventory.update([
    ["A004", 30],
    ["A005", 5]
]);

console.log("Після update:", inventory.items());

// Pop
console.log("Видалений товар:", inventory.pop("A003"));

console.log("Після pop:", inventory.items());

// Get
console.log("Get:", inventory.getOrDefault("A006", 0));

// Перевірка помилки
try {
    inventory.set("A006", -5);
} catch (error) {
    console.log("Помилка:", error.message);
}
