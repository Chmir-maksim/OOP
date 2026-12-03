class Stock {
    constructor(symbol, price) {
        this.symbol = symbol;
        this.price = price;
        this.observers = [];
    }

    attach(observer) {
        this.observers.push(observer);
    }

    detach(observer) {
        this.observers = this.observers.filter(
            item => item !== observer
        );
    }

    setPrice(price) {
        this.price = price;

        for (const observer of this.observers) {
            observer.update(this);
        }
    }
}

class PriceLogger {
    constructor() {
        this.history = [];
    }

    update(stock) {
        this.history.push({
            symbol: stock.symbol,
            price: stock.price
        });

        console.log("Нова ціна:", stock.price);
    }
}

class AlertObserver {
    constructor(threshold) {
        this.threshold = threshold;
    }

    update(stock) {
        if (stock.price > this.threshold) {
            console.log(
                `УВАГА! ${stock.symbol} перевищив поріг ${this.threshold}`
            );
        }
    }
}

// Перевірка
const stock = new Stock("AAPL", 150);

const logger = new PriceLogger();
const alert = new AlertObserver(180);

stock.attach(logger);
stock.attach(alert);

stock.setPrice(160);
stock.setPrice(190);

console.log("Історія:", logger.history);

stock.detach(alert);

stock.setPrice(200);
