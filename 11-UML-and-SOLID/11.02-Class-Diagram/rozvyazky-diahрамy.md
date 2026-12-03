// Клас Product
class Product {
    constructor(name, price) {
        this.name = name;
        this._price = price;
    }
}

// Клас OrderLine
class OrderLine {
    constructor(product, qty) {
        this.product = product;
        this.qty = qty;
    }

    cost() {
        return this.product._price * this.qty;
    }
}

// Клас Order
class Order {
    constructor(customer) {
        this.customer = customer;
        this._lines = [];

        customer.orders.push(this);
    }

    add(product, qty) {
        const line = new OrderLine(product, qty);
        this._lines.push(line);
    }

    pay(payment) {
        const amount = this._lines.reduce(
            (sum, line) => sum + line.cost(), 0
        );

        return payment.charge(amount);
    }
}

// Клас Customer
class Customer {
    constructor(name) {
        this.name = name;
        this.orders = [];
    }
}

// Абстрактний клас Payment
class Payment {
    charge(amount) {
        throw new Error("Метод charge() потрібно реалізувати");
    }
}

// Оплата карткою
class CardPayment extends Payment {
    charge(amount) {
        console.log(`Оплата карткою: ${amount} грн`);
        return true;
    }
}

// Оплата готівкою
class CashPayment extends Payment {
    charge(amount) {
        console.log(`Оплата готівкою: ${amount} грн`);
        return true;
    }
}

// Перевірка роботи програми
const customer = new Customer("Максим");

const product1 = new Product("Ноутбук", 30000);
const product2 = new Product("Мишка", 500);

const order = new Order(customer);

order.add(product1, 1);
order.add(product2, 2);

console.log("Покупець:", customer.name);

console.log("Товари:");

for (const line of order._lines) {
    console.log(
        line.product.name,
        "Кількість:", line.qty,
        "Сума:", line.cost(), "грн"
    );
}

const payment = new CardPayment();

order.pay(payment);

console.log("Кількість замовлень:", customer.orders.length);
