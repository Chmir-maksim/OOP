class Money {
    constructor(amount, currency = "UAH") {
        if (amount < 0 || !Number.isFinite(amount)) {
            throw new Error("Некоректна сума");
        }

        this.amount = amount;
        this.currency = currency;

        Object.freeze(this);
    }

    add(other) {
        if (this.currency !== other.currency) {
            throw new Error("Різні валюти");
        }

        return new Money(
            this.amount + other.amount,
            this.currency
        );
    }
}

let m1 = new Money(100);
let m2 = new Money(200);

let m3 = m1.add(m2);

console.log("Сума:", m3);

// Хешування через Set (ідентичність об'єктів)
let moneySet = new Set([m1, m2, m3]);

console.log("Кількість елементів:", moneySet.size);

// Ключ словника через Map
let moneyMap = new Map();
moneyMap.set(m1, "Перша сума");

console.log(moneyMap.get(m1));

// Спроба змінити поле
try {
    m1.amount = 500;
} catch (error) {
    console.log("Помилка:", error.message);
}

console.log("Початкова сума:", m1.amount);
