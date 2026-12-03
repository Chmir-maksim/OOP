class Money {
    constructor(amount, currency) {
        this.amount = amount;
        this.currency = currency;
    }

    convert(to, provider) {
        const rate = provider.getRate(this.currency, to);

        return new Money(
            this.amount * rate,
            to
        );
    }
}

// Джерело фіксованих курсів
class FixedRates {
    constructor() {
        this.rates = {
            "USD-UAH": 42,
            "EUR-UAH": 44,
            "UAH-USD": 1 / 42,
            "UAH-EUR": 1 / 44
        };
    }

    getRate(from, to) {
        if (from === to) return 1;

        const rate = this.rates[`${from}-${to}`];

        if (rate === undefined) {
            throw new Error("Курс не знайдено");
        }

        return rate;
    }
}

// Обгортка з кешуванням
class CachedRates {
    constructor(provider) {
        this.provider = provider;
        this.cache = new Map();
        this.calls = 0;
    }

    getRate(from, to) {
        const key = `${from}-${to}`;

        if (this.cache.has(key)) {
            return this.cache.get(key);
        }

        this.calls++;

        const rate = this.provider.getRate(from, to);

        this.cache.set(key, rate);

        return rate;
    }
}

// Перевірка
const money = new Money(100, "USD");

const fixed = new FixedRates();
const cached = new CachedRates(fixed);

console.log("Фіксований курс:", money.convert("UAH", fixed));
console.log("Кешований курс:", money.convert("UAH", cached));
console.log("Повторний запит:", money.convert("UAH", cached));

console.log("Кількість звернень до джерела:", cached.calls);
