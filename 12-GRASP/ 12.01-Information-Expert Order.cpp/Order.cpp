class Product {
    constructor(name, price) {
        this.name = name;
        this.price = price;
    }
}

class OrderLine {
    constructor(product, qty) {
        this.product = product;
        this.qty = qty;
    }

    subtotal() {
        return this.product.price * this.qty;
    }
}

class Order {
    constructor(discount_pct = 0) {
        this.discount_pct = discount_pct;
        this.lines = [];
    }

    add(product, qty) {
        this.lines.push(new OrderLine(product, qty));
    }

    total() {
        const subtotal = this.lines.reduce(
            (sum, line) => sum + line.subtotal(), 0
        );

        return subtotal * (1 - this.discount_pct / 100);
    }
}

// Перевірка
const p1 = new Product("Ноутбук", 30000);
const p2 = new Product("Мишка", 500);

const order = new Order(10);

order.add(p1, 1);
order.add(p2, 2);

console.log("Загальна сума:", order.total(), "грн");
